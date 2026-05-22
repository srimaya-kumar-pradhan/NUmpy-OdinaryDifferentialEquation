import numpy as np

# y'(t)=y-t^2+1, y(0)=0.5, 0<=t<=2
# y(t) = (t+1)^2-exp(t)/2
def f(t,y):
    value = y - t*t+1
    return value

# Higher Order Taylor methods, we require
# derivative(f(t,y)) and second_derivative(f(t,y))
# In Python a^b = a**b, a^2 = a*a
def der_f(t,y):
    value = y - t*t-2*t+1
    return value

def sec_der_f(t,y):
    value = y-t*t-2*t-1
    return value

def third_der_f(t,y):
    value = y-t*t-2*t-1
    return value

def fourth_der_f(t,y):
    value = y-t*t-2*t-1
    return value

# Exact solution
def exact_solution(t):
    value = (t+1)*(t+1) - np.exp(t)/2.0
    return value

a = 0
b = 2
alpha = 0.5

taylor_order = 5

n = 10
h = (b-a)/n

y_h = np.zeros(n+1)

t = a
y_h[0] = alpha

for i in range(n):
    sum = 0
    if taylor_order == 1:
        sum = f(t,y_h[i])
    elif taylor_order == 2:
        sum = f(t,y_h[i]) + h*der_f(t,y_h[i])*0.5
    elif taylor_order == 3:
        sum = f(t,y_h[i]) + h*der_f(t,y_h[i])*0.5 + (h*h*sec_der_f(t,y_h[i]))/6
    elif taylor_order == 4:
        sum = f(t,y_h[i]) + h*der_f(t,y_h[i])*0.5 + (h*h*sec_der_f(t,y_h[i]))/6 + (h*h*h*third_der_f(t,y_h[i]))/24
    elif taylor_order == 5:
        sum = f(t,y_h[i]) + h*der_f(t,y_h[i])*0.5 + (h*h*sec_der_f(t,y_h[i]))/6 + (h*h*h*third_der_f(t,y_h[i]))/24 +(h*h*h*h*fourth_der_f(t,y_h[i]))/120
    else:
        print(f"Taylor Order {taylor_order} not implemented!")
        exit()
    y_h[i+1] = y_h[i]+ h*sum
    t = t+h
    print(f"Numerical Solution at {i+1} : {y_h[i+1]}, Analytical Solution : {exact_solution(t)}, Error : {np.abs(y_h[i+1]-exact_solution(t))}")
