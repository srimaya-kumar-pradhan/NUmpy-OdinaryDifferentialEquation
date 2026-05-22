import numpy as np

#Define the function f(t,y)
def f(t,y):
    value = y-t*t+1
    return value

def exact_solution(t):
    value = (t+1)*(t+1) - np.exp(t)*0.5
    return value

a = 0
b = 2
alpha = 0.5

n = 10

h = (b-a)/n

y_h = np.zeros(n+1)
y_h[0] = alpha
t = a

for i in range(n):
    # Euler step applied at h/2 instead of h
    aux_y = y_h[i] + h*0.5*f(t,y_h[i])
    # Compute the slop at (t+h/2, aux_y)
    y_h[i+1] = y_h[i] + h*f(t+h*0.5, aux_y)
    t = t+h
    print(f"At i : {i+1}, Numerical : {y_h[i+1]}, Analytical : {exact_solution(t)}, Error : {np.abs(y_h[i+1]-exact_solution(t))}")
