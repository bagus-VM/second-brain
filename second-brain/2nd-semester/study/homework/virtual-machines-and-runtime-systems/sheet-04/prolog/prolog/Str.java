package prolog;

import java.util.ArrayList;
import java.util.List;

/*
 * Representation for structures, i.e., constants and
 * compound terms.
 */
public class Str extends Term {
    public String name;                          /* constructor name */
    public List<Term> args = new ArrayList<>();  /* constructor arguments */

    /* Constructs a constant with name 'n'. */
    public Str(String n) {
        name = n;
    }

    /* Constructs a functor term with name 'n' and
     * argument list 'args'.
     */
    public Str(String n, Term... args) {
        name = n;
        for (Term t : args) {
            this.args.add(t);
        }
    }

    /* Dereferencing a structure simply yields the structure again. */
    public Term deref() {
        return this;
    }

    /* String representation of the structure. */
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append(name);
        if (!args.isEmpty()) {
            sb.append('(');
            boolean first = true;
            for (Term a : args) {
                if (!first)
                    sb.append(',');
                else
                    first = false;
                sb.append(a);
            }
            sb.append(')');
        }
        return sb.toString();
    }

    /*
     * Unifies two terms.
     * Returns true if and only if the unification succeeded.
     */
    public static boolean unify(Term t1, Term t2) {
        /* When a term is a variable, chase the bindings to
         * the last (unbound) variable or the structure this
         * chain points to.
         */
        t1 = t1.deref();
        t2 = t2.deref();

        /* When one of the terms is a variable (must be unbound
         * due to the use of deref() above), bind the variable
         * to the other term.
         */
        if (t1 instanceof Var v1) {
            v1.bind(t2);
        } else if (t2 instanceof Var v2) {
            v2.bind(t1);
        } else {
            /* When both terms are structures, their constructor names
             * must match and the respective arguments must be unifiable.
             */
            Str f1 = (Str) t1;
            Str f2 = (Str) t2;
            if (!f1.name.equals(f2.name) ||
                    f1.args.size() != f2.args.size()) {
                return false;
            }
            for (int i = 0; i < f1.args.size(); i++) {
                Term a1 = f1.args.get(i);
                Term a2 = f2.args.get(i);
                if (!unify(a1, a2))
                    return false;
            }
        }
        return true;
    }
}
