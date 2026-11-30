import random


def fast_mod_exp(base: int, power: int, modulus: int) -> int:
    """calculate base**power % modulus without computing the full power."""
    result = 1 % modulus
    base %= modulus

    while power > 0:
        if power % 2 == 1:
            result = (result * base) % modulus

        base = (base * base) % modulus
        power //= 2

    return result


def mr_test(number: int, base: int) -> bool:
    """return true if number passes a Miller-Rabin test with this base."""
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False


    base %= number
    if base in (0, 1):
        return True

   
    odd_part = number - 1
    power_of_two_count = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        power_of_two_count += 1

    if fast_mod_exp(base, odd_part, number) == 1:
        return True

    for i in range(power_of_two_count):
        exponent = odd_part * (2 ** i)
        if fast_mod_exp(base, exponent, number) == number - 1:
            return True

    return False


def get_prime(size: int) -> int:
    """generate a probable prime with the requested number of bits."""
    if size < 2:
        raise ValueError("size must be at least 2 bits")

    passed = False
    prime = 0

    while not passed:
        prime = random.randrange(2 ** (size - 1), 2 ** size) | 1

        bases = random.sample(range(2, 1001), 10)

        passed = True
        for base in bases:
            if not mr_test(prime, base):
                passed = False
                break

    return prime


def ee_alg(a: int, b: int) -> tuple:
    """return gcd(a, b), and each value's inverse modulo the other."""
    # Track the remainders 
    old_remainder = a
    remainder = b
    old_a_coefficient, a_coefficient = 1, 0
    old_b_coefficient, b_coefficient = 0, 1

    while remainder != 0:
        quotient = old_remainder // remainder
        new_remainder = old_remainder - quotient * remainder
        new_a_coefficient = old_a_coefficient - quotient * a_coefficient
        new_b_coefficient = old_b_coefficient - quotient * b_coefficient

        old_remainder, remainder = remainder, new_remainder
        old_a_coefficient, a_coefficient = a_coefficient, new_a_coefficient
        old_b_coefficient, b_coefficient = b_coefficient, new_b_coefficient

    gcd = old_remainder
    if gcd != 1:
        return gcd, None, None

  
    return gcd, old_a_coefficient % b, old_b_coefficient % a


def mod_inv(num: int, modulus: int) -> int:
    """return the modular inverse of num modulo modulus."""
    return ee_alg(num, modulus)[1]