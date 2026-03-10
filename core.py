import math

# Constants

def morloc_pi():
    return math.pi

def morloc_e():
    return math.e

# Trigonometric

def morloc_sin(x):
    return math.sin(x)

def morloc_cos(x):
    return math.cos(x)

def morloc_tan(x):
    return math.tan(x)

def morloc_asin(x):
    return math.asin(x)

def morloc_acos(x):
    return math.acos(x)

def morloc_atan(x):
    return math.atan(x)

def morloc_atan2(y, x):
    return math.atan2(y, x)

# Hyperbolic

def morloc_sinh(x):
    return math.sinh(x)

def morloc_cosh(x):
    return math.cosh(x)

def morloc_tanh(x):
    return math.tanh(x)

def morloc_asinh(x):
    return math.asinh(x)

def morloc_acosh(x):
    return math.acosh(x)

def morloc_atanh(x):
    return math.atanh(x)

# Exponential and logarithmic

def morloc_exp(x):
    return math.exp(x)

def morloc_log2(x):
    return math.log2(x)

def morloc_log10(x):
    return math.log10(x)

# Roots

def morloc_sqrt(x):
    return math.sqrt(x)

# Rounding

def morloc_round(x):
    return float(round(x))

def morloc_ceil(x):
    return float(math.ceil(x))

def morloc_floor(x):
    return float(math.floor(x))

# Sign

def morloc_sign(x):
    if x > 0:
        return type(x)(1)
    elif x < 0:
        return type(x)(-1)
    else:
        return type(x)(0)
