import prolog.Continuation;
import prolog.Str;
import prolog.Term;
import prolog.Var;

import static prolog.Str.unify;

public class Main {
    static void edge(Continuation cont, Term X, Term Y) {
        Term a = new Str("a");
        Term b = new Str("b");
        Term c = new Str("c");
        Term d = new Str("d");

        Var.pushTrail();
        if (unify(a, X) && unify(b, Y))       // edge(a,b).
            cont.call();
        Var.resetVars();
        if (unify(b, X) && unify(c, Y))       // edge(b,c).
            cont.call();
        Var.resetVars();
        if (unify(c, X) && unify(d, Y))       // edge(c,d).
            cont.call();
        Var.resetVars();
        Var.popTrail();
    }

    // path(X,Y) :- edge(X,Y).
    static void path1(Continuation cont, Term X, Term Y) {
        edge(cont, X, Y);
    }

    // path(X,Y) :- edge(X,Z), path(Z,Y).
    static void path2(Continuation cont, Term X, Term Y) {
        Var Z = new Var();
        Continuation cont_path = () -> {
            path(cont, Z, Y);
        };
        edge(cont_path, X, Z);
    }

    static void path(Continuation cont, Term X, Term Y) {
        Var.pushTrail();
        path1(cont, X, Y);
        Var.resetVars();
        path2(cont, X, Y);
        Var.resetVars();
        Var.popTrail();
    }

    static void query() {
        Term S = new Var();
        Term c = new Str("c");

        Continuation done = () -> {
            System.out.println("Solution: S=" + S);
        };

        Var.initTrail();
        path(done, S, c);
    }


    // conc([], L, L).
    static void conc1(Continuation cont, Term X, Term Y, Term Z) {
        Term nil = new Str("nil");
        if (unify(nil, X) && unify(Y, Z))
            cont.call();
    }

    // conc([A|La], Y, [A|Lb]) :- conc(La, Y, Lb).
    static void conc2(Continuation cont, Term X, Term Y, Term Z) {
        Term A = new Var();
        Term La = new Var();
        Term Lb = new Var();
        Term consALa = new Str("cons", A, La);
        Term consALb = new Str("cons", A, Lb);
        if (unify(consALa, X) && unify(consALb, Z))
            conc(cont, La, Y, Lb);
    }

    static void conc(Continuation cont, Term X, Term Y, Term Z) {
        Var.pushTrail();
        conc1(cont, X, Y, Z);
        Var.resetVars();
        conc2(cont, X, Y, Z);
        Var.resetVars();
        Var.popTrail();
    }

    // sublist(S,L) :- conc(L1, L2, L), conc(S, L3, L2).
    static void sublist(Continuation cont, Term S, Term L) {
        Term L1 = new Var();
        Term L2 = new Var();
        Term L3 = new Var();

        Continuation c = () -> {
            conc(cont, S, L3, L2);
        };

        conc(c, L1, L2, L);
    }

    static void query_sublist() {
        Var S = new Var();

        Term l3 = new Str("nil");
        Term l2 = new Str("cons", new Str("c"), l3);
        Term l1 = new Str("cons", new Str("b"), l2);
        Term list = new Str("cons", new Str("a"), l1);

        Continuation done = () -> {
            System.out.println("Solution: S=" + S);
        };

        Var.initTrail();
        sublist(done, S, list);
    }

    public static void main(String[] args) {
        query();

        // System.out.println("sublists:");
        // query_sublist();
    }
}
