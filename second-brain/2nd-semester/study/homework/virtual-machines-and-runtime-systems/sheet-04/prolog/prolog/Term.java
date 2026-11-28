package prolog;

/*
 * Abstract base class for all terms.
 */
public abstract class Term {
    /* Dereferences a variable if it is bound. */
    public abstract Term deref();

    /* String representation for the term. */
    @Override
    public abstract String toString();
}
