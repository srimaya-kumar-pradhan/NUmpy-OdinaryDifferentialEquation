import numpy as np
import matplotlib.pyplot as plt

# RHS of ODE
def f(t, y):
    return 2*(t+1) - 0.5*np.exp(t)

# Exact solution
def known_sol(t):
    return (t+1)**2 - 0.5*np.exp(t)

if __name__ == "__main__":

    np.set_printoptions(precision=5, suppress=True)

    a = 0
    b = 0.2

    number_points = 50

    ti = np.linspace(a, b, number_points)

    h = (b-a)/(number_points-1)

    print(f"Number of Points : {number_points}")
    print(f"h                : {h}")

    y_h = np.zeros(number_points)

    # Correct initial condition
    y_h[0] = known_sol(0)

    # Error bound constants
    M = 2
    L = 1

    print(f"t[0] : {ti[0]:.2f}, "
          f"y_h[0] : {y_h[0]:.6f}, "
          f"y[0] : {known_sol(0):.6f}, "
          f"Error : {np.abs(known_sol(ti[0])-y_h[0]):.6f}")

    for i in range(1, number_points):

        y_h[i] = y_h[i-1] + h*f(ti[i-1], y_h[i-1])

        solution = known_sol(ti[i])

        error = np.abs(solution-y_h[i])

        theoretical_bound = ((h*M)/(2*L))*(
            np.exp(L*(ti[i]-a)) - 1
        )

        print(f"t[{i}] : {ti[i]:.2f}, "
              f"y_h[{i}] : {y_h[i]:.6f}, "
              f"y[{i}] : {solution:.6f}, "
              f"Error : {error:.6f}, "
              f"Theory : {theoretical_bound:.6f}")

    x_dense = np.linspace(a, b, 100)

    fx_dense = known_sol(x_dense)

    plt.figure(figsize=(10,6))

    plt.plot(x_dense, fx_dense,
             label="$y(t)$",
             linewidth=2)

    plt.scatter(ti, y_h,
                color="black",
                label="$y_h(t)$")

    plt.title("Euler Method")

    plt.xlabel("$t$")

    plt.ylabel("$y(t)$")

    plt.legend()

    plt.grid(True)

    plt.show()
