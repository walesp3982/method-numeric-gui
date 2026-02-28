def f(x):
    return x**3 - x - 2


def secante(x0, x1, tol=1e-6, max_iter=100):
    print(
        f"{'error':>12} | {'x_i+1':>12} | {'x_i':>12} | {'x_i-1':>12} | {'f(x_i)':>12} | {'f(x_i-1)':>12}"
    )
    print("-" * 86)

    for _ in range(max_iter):
        fx0 = f(x0)
        fx1 = f(x1)

        # Evitar división por cero
        if fx1 - fx0 == 0:
            print("División por cero detectada.")
            break

        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        error = abs(x2 - x1)

        print(
            f"{error:12.6f} | {x2:12.6f} | {x1:12.6f} | {x0:12.6f} | {fx1:12.6f} | {fx0:12.6f}"
        )

        if error < tol:
            print("\nRaíz aproximada:", round(x2, 6))
            return x2

        x0, x1 = x1, x2

    print("\nSe alcanzó el número máximo de iteraciones.")
    return None


# Valores iniciales
secante(1.0, 2.0)
print("hola mundo")
