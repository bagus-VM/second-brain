import java.util.function.Function;

/* Simple demonstration of a lambda expression in Java. */
public class Lambda {
	public static void main(String[] args) {
		Function<Integer,Integer> f = (i) -> {
			return i + 1;
		};

		for (int i = 0; i < 10; ++i)
			System.out.println(f.apply(i));
	}
}
