import numpy as np

#y''=3y'+2y+exp(x) in 0<=x<=1, with alpha = 1 and beta =2.
# y = (1-2/(exp(2)-exp(1)))*exp(x) + (2/(exp(2)-exp(1)))*exp(2x) - x*exp(x)
#
def exact_solution(x):
    value = (np.exp(2)*(np.exp(2*x)-np.exp(-2*x)))/(np.exp(4)-1)+x
    return value

a = 0.0
b = 1.0
alpha = 0
beta = 2

# We are assuming that we have divided [a,b] internally with n points.
# x0 = a and x_{n+1} = b
# Unknown points are n, i.e., for the points x1, x2, ..., xn
n = 1000
h = (b-a)/n
A = np.zeros((n, n))
b = np.zeros(n)
y = np.zeros(n)

# Matrix has two indices (i,j). But for a triadiagonal matrix, we can also use only one index
# The diagonal can be identified by A[i][i]
# The super diagonal, i.e., diagonal above the diagonal can be identified by A[i][i+1]
# The sub diagonal, i.e., diagonal below the diagonal can be identified by A[i-1][i]
# b[i] = r[i]*h^2, where r[i] = -4*x[i], x[i]= a + i*h
for i in range(n):
        A[i][i] = -2-4*h*h
        b[i] = -4*(a + (i+1)*h)*h*h
        if i != n-1:
            A[i][i+1] = 1
        if i > 0:
            A[i][i-1] = 1

# Incorporate Boundary Conditions, which changes b at 0 and n-1 coordinate
b[0] = b[0] - alpha
b[n-1] = b[n-1] - beta

y = np.linalg.solve(A,b)
y_analytical = np.zeros(n)
for i in range(n):
    y_analytical[i] = exact_solution(a+i*h)

l2_norm = np.linalg.norm(y - y_analytical, 2)
print(f"The L2 norm : {l2_norm}")
#for i in range(n):
#    y_exact = exact_solution(a+i*h)
#    print(f"i : {i}, Numerical : {y[i]}, Exact : {y_exact}, Error : {np.abs(y_exact-y[i])}")
