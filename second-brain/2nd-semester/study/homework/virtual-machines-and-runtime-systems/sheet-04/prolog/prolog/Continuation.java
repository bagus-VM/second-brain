package prolog;

/*
 * Continuations are represented as function objects
 * with the single method call().
 */
@FunctionalInterface
public interface Continuation {
    void call();
}
