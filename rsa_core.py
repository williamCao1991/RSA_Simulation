import random

from rsa_prereqs import get_prime, ee_alg, fast_mod_exp
from rsa_output import output_keygen


def key_gen(size: int) -> ((int, int), (int, int)):
    """Generate a public/private RSA key pair for an n of the requested size."""
    if size < 4:
        raise ValueError("size must be at least 4 bits")

    prime_size = size // 2
    p = get_prime(prime_size)
    q = get_prime(prime_size)
    while q == p:
        q = get_prime(prime_size)

    n = p * q
    ttnt = (p - 1) * (q - 1)

    e = random.randint(3, p - 2)
    while ee_alg(e, ttnt)[0] != 1:
        e = random.randint(3, p - 2)

    d = ee_alg(e, ttnt)[1]
    if d is None:
        raise RuntimeError("could not generate an RSA private exponent")

    output_keygen(p, q, n, ttnt, e, d)
    return (n, e), (n, d)


def encrypt(message: int, key: (int, int)) -> int:
    """Apply RSA encryption or decryption with (n, exponent)."""
    n, exponent = key
    return fast_mod_exp(message, exponent, n)