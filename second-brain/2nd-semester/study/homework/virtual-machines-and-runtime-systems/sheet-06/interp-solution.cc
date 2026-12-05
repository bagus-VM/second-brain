#include <cstdint>
#include <cstdlib>
#include <iostream>

using namespace std;

// The byte code instructions (unchanged from the sheet's skeleton)
enum bytecode {
    Cst = 0,
    Dup = 1,
    Add = 2,
    IfNe = 3,
    Stop = 4
};

#ifdef DEBUG
#define SHOWSTATE(code) showState(code)
#else
#define SHOWSTATE(code)
#endif

class Interpreter {
private:
    int stack[10];
    int *tos;

protected:
    const int8_t *codes;
    const int nCodes;

public:
    Interpreter(int8_t *codes, int nCodes)
        : tos(&stack[0]), codes(codes), nCodes(nCodes) {}

    inline void push(int val) { *tos++ = val; }
    inline int  pop()         { return *--tos; }
    inline int& top()         { return tos[-1]; }

    void dumpStack() {
        cerr << "Operand stack:";
        for (int *p = stack; p < tos; ++p) {
            cerr << " " << *p;
        }
        cerr << endl;
    }

    void showState(const char *str) {
        dumpStack();
        cerr << "Next instruction: " << str << endl;
    }

    void showState(int8_t code) {
        const char *str;
        switch (code) {
        case Cst: str = "Cst"; break;
        case Dup: str = "Dup"; break;
        case Add: str = "Add"; break;
        case IfNe: str = "IfNe"; break;
        case Stop: str = "Stop"; break;
        default: str = "???";
        }
        showState(str);
    }

    int countInstructions() const {
        int ip = 0, nInstr = 0;
        while (ip < nCodes) {
            ++nInstr;
            switch (codes[ip++]) {
            case Cst:
            case IfNe: ++ip; break;
            }
        }
        return nInstr;
    }

    virtual void interpret() = 0;
};

class FDE : public Interpreter {
public:
    using Interpreter::Interpreter;

    void interpret() override {
        int ip = 0;
        while (1) {
            SHOWSTATE(codes[ip]);
            switch (codes[ip++]) {
            case Cst: push(codes[ip++]); break;
            case Dup: push(top()); break;
            case Add: { int v = pop(); top() += v; break; }
            case IfNe: {
                int offset = codes[ip++];
                if (pop() != 0)
                    ip += offset;
                break;
            }
            case Stop: return;
            }
        }
    }
};

class Threaded : public Interpreter {
public:
    using Interpreter::Interpreter;

    void interpret() override {
        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };

        int ip = 0;
        goto *impls[codes[ip++]];

    cst:
        SHOWSTATE(Cst);
        push(codes[ip++]);
        goto *impls[codes[ip++]];

    dup:
        SHOWSTATE(Dup);
        push(top());
        goto *impls[codes[ip++]];

    add:
        SHOWSTATE(Add);
        { int v = pop(); top() += v; }
        goto *impls[codes[ip++]];

    ifne:
        SHOWSTATE(IfNe);
        {
            int offset = codes[ip++];
            if (pop() != 0)
                ip += offset;
        }
        goto *impls[codes[ip++]];

    stop:
        SHOWSTATE(Stop);
        return;
    }
};

class DirectThreaded : public Interpreter {
private:
    struct instruction {
        void *impl;
        union {
            int val;
            instruction *target;
        };
    };

public:
    using Interpreter::Interpreter;

    void interpret() override {
        const int nInstr = countInstructions();
        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };
        instruction instrs[nInstr];

        // Pass 1: remember the byte offset of every instruction.
        int offsets[nInstr];
        int ip = 0, n = 0;
        while (ip < nCodes) {
            offsets[n++] = ip;
            switch (codes[ip++]) {
            case Cst:
            case IfNe: ++ip; break;
            }
        }

        // Pass 2: decode opcodes and operands into the instruction array.
        ip = 0; n = 0;
        while (ip < nCodes) {
            int op = codes[ip++];
            instrs[n].impl = impls[op];
            if (op == Cst) {
                instrs[n].val = codes[ip++];
            } else if (op == IfNe) {
                int offset = codes[ip++];
                int targetOffset = ip + offset;
                int t = 0;
                while (offsets[t] != targetOffset) ++t;
                instrs[n].target = &instrs[t];
            }
            ++n;
        }

        instruction *current = &instrs[0];
        goto *current->impl;

    cst:
        SHOWSTATE(Cst);
        push(current->val);
        ++current;
        goto *current->impl;

    dup:
        SHOWSTATE(Dup);
        push(top());
        ++current;
        goto *current->impl;

    add:
        SHOWSTATE(Add);
        { int v = pop(); top() += v; }
        ++current;
        goto *current->impl;

    ifne:
        SHOWSTATE(IfNe);
        if (pop() != 0)
            current = current->target;
        else
            ++current;
        goto *current->impl;

    stop:
        SHOWSTATE(Stop);
        return;
    }
};

class SuperDirectThreaded : public Interpreter {
private:
    enum superop { OP_CST, OP_DUP, OP_ADD, OP_IFNE, OP_STOP,
                   OP_CST_ADD, OP_DUP_IFNE };

    struct instruction {
        void *impl;
        union {
            int val;
            instruction *target;
        };
    };

    struct decoded {
        int offset;      // byte offset in the original program
        int op;
        int val;         // constant or branch offset
        int targetOffset;
    };

public:
    using Interpreter::Interpreter;

    void interpret() override {
        const int nOrig = countInstructions();
        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop,
                          &&cst_add, &&dup_ifne };

        decoded orig[nOrig];
        int ip = 0, n = 0;
        while (ip < nCodes) {
            orig[n].offset = ip;
            orig[n].op = codes[ip++];
            orig[n].val = 0;
            orig[n].targetOffset = -1;
            if (orig[n].op == Cst) {
                orig[n].val = codes[ip++];
            } else if (orig[n].op == IfNe) {
                orig[n].val = codes[ip++];
                orig[n].targetOffset = ip + orig[n].val;
            }
            ++n;
        }

        // Fuse Cst -1;Add and Dup;IfNe. The fused program has fewer
        // instructions, so original byte offsets are remapped to new slots.
        int fusedOp[nOrig];
        int fusedVal[nOrig];
        int fusedTargetOffset[nOrig];
        int fusedStartOffset[nOrig];
        int nFused = 0;
        for (int i = 0; i < nOrig; ++i) {
            fusedStartOffset[nFused] = orig[i].offset;
            fusedVal[nFused] = 0;
            fusedTargetOffset[nFused] = -1;
            if (orig[i].op == Cst && orig[i].val == -1 &&
                i + 1 < nOrig && orig[i + 1].op == Add) {
                fusedOp[nFused++] = OP_CST_ADD;
                ++i;
            } else if (orig[i].op == Dup &&
                       i + 1 < nOrig && orig[i + 1].op == IfNe) {
                fusedOp[nFused] = OP_DUP_IFNE;
                fusedTargetOffset[nFused] = orig[i + 1].targetOffset;
                ++nFused;
                ++i;
            } else {
                fusedOp[nFused] = orig[i].op;
                fusedVal[nFused] = orig[i].val;
                fusedTargetOffset[nFused] = orig[i].targetOffset;
                ++nFused;
            }
        }

        instruction instrs[nFused];
        for (int i = 0; i < nFused; ++i) {
            instrs[i].impl = impls[fusedOp[i]];
            if (fusedOp[i] == OP_CST) {
                instrs[i].val = fusedVal[i];
            } else if (fusedOp[i] == OP_IFNE || fusedOp[i] == OP_DUP_IFNE) {
                int t = 0;
                while (fusedStartOffset[t] != fusedTargetOffset[i]) ++t;
                instrs[i].target = &instrs[t];
            }
        }

        instruction *current = &instrs[0];
        goto *current->impl;

    cst:
        SHOWSTATE(Cst);
        push(current->val);
        ++current;
        goto *current->impl;

    dup:
        SHOWSTATE(Dup);
        push(top());
        ++current;
        goto *current->impl;

    add:
        SHOWSTATE(Add);
        { int v = pop(); top() += v; }
        ++current;
        goto *current->impl;

    ifne:
        SHOWSTATE(IfNe);
        if (pop() != 0)
            current = current->target;
        else
            ++current;
        goto *current->impl;

    stop:
        SHOWSTATE(Stop);
        return;

    cst_add:
        // Cst -1; Add  ==  top() -= 1
        SHOWSTATE(Cst);
        top() -= 1;
        ++current;
        goto *current->impl;

    dup_ifne:
        // Dup; IfNe leaves the original value on the stack and branches on it.
        SHOWSTATE(Dup);
        if (top() != 0)
            current = current->target;
        else
            ++current;
        goto *current->impl;
    }
};

// A simple program which expects a value on the operand stack
// and decrements the value in a loop until it reaches 0.
static int8_t prog[] = {
    Cst, -1,
    Add,
    Dup,
    IfNe, -6,
    Stop
};
static const int prog_size = sizeof(prog)/sizeof(*prog);

int main(int argc, char *argv[]) {
    Interpreter *interp;

    int variant = argc >= 2 ? atoi(argv[1]) : 0;
    switch (variant) {
    case 0:
        cout << "Using fetch-decode-execute interpreter." << endl;
        interp = new FDE(prog, prog_size);
        break;
    case 1:
        cout << "Using threaded interpreter." << endl;
        interp = new Threaded(prog, prog_size);
        break;
    case 2:
        cout << "Using direct threaded interpreter." << endl;
        interp = new DirectThreaded(prog, prog_size);
        break;
    case 3:
        cout << "Using direct threaded interpreter with super instructions." << endl;
        interp = new SuperDirectThreaded(prog, prog_size);
        break;
    default:
        cerr << "Invalid choice for interpreter implementation." << endl;
        return 1;
    }

    interp->push(argc >= 3 ? atoi(argv[2]) : 3);
    interp->interpret();

    return 0;
}