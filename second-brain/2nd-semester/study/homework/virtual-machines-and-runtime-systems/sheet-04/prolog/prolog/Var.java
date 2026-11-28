package prolog;

import java.util.*;

/*
 * Representation of a variable and
 * trail management.
 */
public class Var extends Term {
    /* When there are several alternatives for a
     * predicate, we push an initially empty set of variables on
     * the trail. This set takes all the variables
     * that are bound while processing the alternative.
     */
    private static Stack<Set<Var>> trail;

    /* The term this variable is bound to, if any.
     * When binding==null, the variable is unbound.
     */
    private Term binding;

    /* New variables are unbound. */
    public Var() {
        binding = null;
    }

    /* Dereferences the 'binding' chain until we find an
     * unbound variable or a non-variable.
     */
    public Term deref() {
        return binding != null ? binding.deref() : this;
    }

    @Override
    public String toString() {
        return binding != null ? binding.toString() : "<<unbound>>";
    }

    /* Binds this variable to the term 't'.
     */
    public void bind(Term t) {
        trail.peek().add(this);
        binding = t;
    }

    /* Initializes the trail.
     * We put an empty set on the trail so
     * bindings outside any alternative handling
     * can uniformly be handled in bind().
     */
    public static void initTrail() {
        trail = new Stack<Set<Var>>();
        pushTrail();
    }

    /* Pushes an empty set on the top of the trail. */
    public static void pushTrail() {
        trail.push(new HashSet<Var>());
    }

    /* Removes the topmost set from the trail. */
    public static void popTrail() {
        trail.pop();
    }

    /* Unbinds all variables mentioned in the top of the trail. */
    public static void resetVars() {
        for (Var v : trail.peek()) {
            v.binding = null;
        }
        trail.peek().clear();
    }

};

