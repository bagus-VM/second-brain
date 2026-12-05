#include <cstdint>
#include <iostream>

using namespace std;

// The byte code instructions
enum bytecode {
    // Push a constant C onto the operand stack.
    // The constant value is stored in the byte
    // following the Cst code.
    // Stack effect: ... -> ... C
    Cst = 0,

    // Duplicate the top stack slot.
    // Stack effect: ... V -> ... V V
    Dup = 1,

    // Add the values in the two topmost stack slots.
    // Stack effect: ... V W -> ... (V+W)
    Add = 2,

    // Pop a value from the operand stack and if the value
    // is not 0, add an offset (stored in the byte following
    // the IfNe code) to the instruction pointer. The offset is
    // relative to the instruction following IfNe, i.e.,
    // code sequence IfNe 0 jumps to the following instruction
    // (as if no jump had occurred), IfNe -2 jumps
    // to the IfNe itself (because IfNe -2 is 2 bytes long), etc.
    // When the value taken from the stack is 0, continue with
    // the next instruction (no jump is performed).
    // Stack effect: ... V -> ...
    IfNe = 3,

    // Stop the execution
    Stop = 4
};

// When DEBUG is set during compilation, the macro
// SHOWSTATE outputs the stack contents and the
// next instruction (code) to be executed. When
// DEBUG is not set, no code to show the state is inserted.
#ifdef DEBUG
#define SHOWSTATE(code) showState(code)
#else
#define SHOWSTATE(code)
#endif

class Interpreter {
private:
    int stack[10];   // stack with 10 slots for int values
    int *tos;        // top-of-stack, points to the next free(!) slot

protected:
    const int8_t *codes;   // the byte codes of the program to execute
    const int nCodes;      // how long is the code (in bytes)

public:
    Interpreter(int8_t *codes, int nCodes)
        : tos(&stack[0]), codes(codes), nCodes(nCodes) {}

    // Push a value onto the stack
    inline void push(int val) { *tos++ = val;  }

    // Pop a value from the stack
    inline int  pop()         { return *--tos; }

    // Look at the value at the top of the stack.
    // A reference is returned, so the value can be modified.
    inline int& top()         { return tos[-1];}

    // Dump the stack contents
    void dumpStack() {
        cerr << "Operand stack:";
        for (int *p=stack; p<tos; ++p) {
            cerr << " " << *p;
        }
        cerr << endl;
    }

    // Show the stack contents and which instruction ('str')
    // is to be executed next.
    void showState(const char *str) {
        dumpStack();
        cerr << "Next instruction: " << str << endl;
    }

    // Variant of showState() that takes a byte code value
    // to denote the instruction.
    void showState(int8_t code) {
        const char *str;
        switch(code) {
        case Cst: str = "Cst"; break;
        case Dup: str = "Dup"; break;
        case Add: str = "Add"; break;
        case IfNe: str = "IfNe"; break;
        case Stop: str = "Stop"; break;
        default: str = "???";
        }
        showState(str);
    }

    // Count the number of instructions.
    // As some instructions need more than 1 byte,
    // this is, in general, less than the number
    // of bytes stored in the attribute 'nCodes'.
    int countInstructions() const {
        int ip = 0, nInstr = 0;
        while (ip < nCodes) {
            ++nInstr;
            switch(codes[ip++]) {
            case Cst:
            case IfNe: ++ip; break; // Cst and IfNe have a second byte
            }
        }
        return nInstr;
    }

    // Call the interpretation method
    virtual void interpret() = 0;
};


class FDE : public Interpreter {
public:
    using Interpreter::Interpreter;

    // Fetch-Decode-Execute interpreter
    void interpret() override {
        int ip = 0;
        while(1) {
            SHOWSTATE(codes[ip]);
            switch(codes[ip++]) {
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

    // Interpretation with threading
    void interpret() override {
        // Jump table for the implementations of the different
        // instructions. The offsets in the array must match the
        // bytecode value of the instruction, e.g., Dup has code 1;
        // therefore, impls[1] == &&dup, etc.
        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };

        // Initialize 'ip' and jump to the implementation of the
        // first instruction in the program.
        int ip = 0;
        goto *impls[codes[ip++]];

    cst:
        SHOWSTATE(Cst);
        // please implement

    dup:
        SHOWSTATE(Dup);
        // please implement

    add:
        SHOWSTATE(Add);
        // please implement

    ifne:
        SHOWSTATE(IfNe);
        // please implement

    stop:
        SHOWSTATE(Stop);
        return;
    }
};

class DirectThreaded : public Interpreter {
private:
    // Structure to store decoded instructions.
    struct instruction {
        void *impl;  // points to the implementation for the instruction
        union {
            // store either:
            int val;             // an int value (for Cst), or
            instruction *target; // a pointer to the implementation of the jump target for IfNe.
        };
    };

public:
    using Interpreter::Interpreter;

    void interpret() override {
        const int nInstr = countInstructions();

        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };

        // array to store th decoded instructions
        instruction instrs[nInstr];

        // please implement: decode the byte code program and
        // store it in 'instrs'.

        // Initialize 'current' to point to the first instruction
        // and jump to its implementation.
        instruction *current = &instrs[0];
        goto *current->impl;

    cst:
        SHOWSTATE(Cst);
        // please implement

    dup:
        SHOWSTATE(Dup);
        // please implement

    add:
        SHOWSTATE(Add);
        // please implement

    ifne:
        SHOWSTATE(IfNe);
        // please implement

    stop:
        SHOWSTATE(Stop);
        return;
    }
};

class SuperDirectThreaded : public Interpreter {
private:
    // Structure to store decoded instructions.
    struct instruction {
        void *impl;  // points to the implementation for the instruction
        union {
            // store either:
            int val;             // an int value (for Cst), or
            instruction *target; // a pointer to the implementation of the jump target for IfNe.
        };
    };

public:
    using Interpreter::Interpreter;

    void interpret() override {
        int nInstr = countInstructions();

        void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };

        // array to store th decoded instructions
        instruction instrs[nInstr];

        // please implement: decode the byte code program and
        // store it in 'instrs'.

        // Initialize 'current' to point to the first instruction
        // and jump to its implementation.
        instruction *current = &instrs[0];
        goto *current->impl;

    cst:
        SHOWSTATE(Cst);
        // please implement

    dup:
        SHOWSTATE(Dup);
        // please implement

    add:
        SHOWSTATE(Add);
        // please implement

    ifne:
        SHOWSTATE(IfNe);
        // please implement

    stop:
        SHOWSTATE(Stop);
        return;

        // add implementations for super instructions here
    }
};

// A simple program which expects a value on the operand stack
// and decrements the value in a loop until it reaches 0.
static int8_t prog[] = {
    Cst, -1,     // push constant -1 onto the stack
    Add,         // add the two topmost stack slots
    Dup,         // duplicate the topmost stack slot
    IfNe, -6,    // pop topmost value and jump to the Cst instruction if not 0
                 // (which is 6 bytes before the following instruction)
    Stop         // stop the execution
};
static const int prog_size = sizeof(prog)/sizeof(*prog);

/*
 * The interpreter takes up to two arguments.
 * The first argument is the interpretation mode:
 *    0  fetch-decode-execute (default)
 *    1  threaded
 *    2  direct threaded
 *    3  direct threaded with super instructions
 * The second argument specifies the number of
 * iterations performed by the byte code program.
 * The default value is 3.
 */
int main(int argc, char *argv[]) {
    Interpreter *interp;

    int variant = argc >= 2 ? atoi(argv[1]) : 0;
    switch(variant) {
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
