import numpy as np

def bisection_method(func, a, b, tol=1e-5, max_iter=100):
    if func(a) * func(b) >= 0:
        return None
    history = []
    for i in range(max_iter):
        c = (a + b) / 2
        f_c = func(c)
        history.append(abs(f_c))
        if abs(f_c) < tol:
            return {"root": c, "iterations": i, "history": history, "converged": True}
        if func(a) * f_c < 0:
            b = c
        else:
            a = c
    c = (a + b) / 2
    return {"root": c, "iterations": max_iter, "history": history, "converged": False}

def newton_raphson(func, dfunc, x0, tol=1e-5, max_iter=100):
    x = x0
    history = []
    for i in range(max_iter):
        f_val = func(x)
        history.append(abs(f_val))
        if abs(f_val) < tol:
            return {"root": x, "iterations": i, "history": history, "converged": True}
        df_val = dfunc(x)
        if df_val == 0:
            return {"root": None, "iterations": i, "history": history, "converged": False}
        x = x - f_val / df_val
    return {"root": x, "iterations": max_iter, "history": history, "converged": False}

def secant_method(func, x0, x1, tol=1e-5, max_iter=100):
    history = []
    for i in range(max_iter):
        fx0 = func(x0)
        fx1 = func(x1)
        history.append(abs(fx1))
        
        if abs(fx1 - fx0) < 1e-12:
            return {"root": x1, "iterations": i, "history": history, "converged": False}
        
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)

        if abs(func(x2)) < tol:
            return {"root": x2, "iterations": i + 1, "history": history, "converged": True}
        
        x0, x1 = x1, x2
    
    return {"root": x1, "iterations": max_iter, "history": history, "converged": False}

def trapezoidal_rule(y_values, dx):
    """Numerical integration using Trapezoidal rule."""
    return (dx / 2) * (y_values[0] + 2 * sum(y_values[1:-1]) + y_values[-1])

def simpson_rule(y_values, dx):
    """Numerical integration using Simpson's 1/3 rule."""
    n = len(y_values) - 1
    if n % 2 != 0:
        # Fallback to trapezoidal for last segment if odd
        return trapezoidal_rule(y_values, dx)

    total = y_values[0] + y_values[-1]
    for i in range(1, n, 2):
        total += 4 * y_values[i]
    for i in range(2, n, 2):
        total += 2 * y_values[i]
    return (dx / 3) * total

def gaussian_elimination(A, b):
    """Manual implementation of Gaussian Elimination for Ax = b."""
    n = len(b)
    # Augment matrix
    Ab = np.hstack([A.astype(float), b.reshape(-1, 1).astype(float)])

    for i in range(n):
        # Pivoting
        pivot = i + np.argmax(np.abs(Ab[i:, i]))
        # Ab[[i, pivot]] = Ab[[pivot, i]]
        Ab[[i, pivot]] = Ab[[pivot, i]]

        # Eliminate
        for j in range(i + 1, n):
            factor = Ab[j, i] / Ab[i, i]
            Ab[j, i:] -= factor * Ab[i, i:]

    # Back substitution
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (Ab[i, n] - np.dot(Ab[i, i + 1 : n], x[i + 1 : n])) / Ab[i, i]
    return x

def central_difference(func, x, h=1e-5):
    return (func(x + h) - func(x - h)) / (2 * h)
