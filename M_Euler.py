import numpy as np

def f(t,y):
    value = y-t*t+1
    return value

# Exact Solution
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
    aux_y = y_h[i] + h*f(t,y_h[i])
    y_h[i+1] = y_h[i] + h*0.5*(f(t,y_h[i]) + f(t+h,aux_y))
    t = t+h
    print(f"Numerical Solution at {i+1} : {y_h[i+1]}, Analytical Solution : {exact_solution(t)}, Error : {np.abs(y_h[i+1]-exact_solution(t))}")
