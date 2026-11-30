import random
import hashlib

from rsa_core import encrypt
from rsa_output import dig_sig_output, dig_cert_output, authentication_output


def dig_sig(message: str, priv_key: (int, int)) -> str:
    """Create a SHA-256-based RSA digital signature."""
    msg_hash = hashlib.sha256(message.encode("utf-8")).digest()
    hash_int = int.from_bytes(msg_hash, byteorder="big")
    signature = encrypt(hash_int, priv_key)
    dig_sig_output(message, msg_hash, hash_int, str(signature))
    return str(signature)


def dig_cert(name: str, public_key: (int, int), signing_key: (int, int)) -> str:
    """Create a certificate binding a name to a public key."""
    message = name + " " + str(public_key)
    signature = dig_sig(message, signing_key)
    dig_cert_output(message, signing_key, signature)
    return message + " " + signature


def authentication(name: str, pub_key: (int, int), priv_key: (int, int), signing_key: (int, int),
                   verification_key: (int, int)) -> bool:
    """Demonstrate certificate creation and private-key authentication."""
    certificate = dig_cert(name, pub_key, signing_key)

    n = pub_key[0]
    if n < 2:
        raise ValueError("public key modulus must be at least 2")
    verification_num = random.randrange(2, n)

    encrypted_num = encrypt(verification_num, priv_key)
    decrypted_num = encrypt(encrypted_num, pub_key)

    authentication_output(
        name,
        pub_key,
        priv_key,
        signing_key,
        verification_key,
        certificate,
        verification_num,
        encrypted_num,
        decrypted_num,
    )
    return decrypted_num == verification_num