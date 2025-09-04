import math
import numpy as np

def check_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def generate_primes(limit):
    """Generate all prime numbers up to limit"""
    primes = []
    for num in range(2, limit + 1):
        if check_prime(num):
            primes.append(num)
    return primes

def prime_factorization(n):
    """Get prime factorization of a number"""
    factors = []
    d = 2
    while d * d <= n:
        while (n % d) == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors