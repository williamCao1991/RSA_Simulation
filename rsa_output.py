output_file = None


def output(text: str) -> None:
    print(text)
    output_file.write(text + "\n")


def output_row(label: str, value):
    output("{:10s}|{}".format(label, value))


def output_rows(rows: list):
    for row in rows:
        output_row(row[0], row[1])


def output_keygen(p: int, q: int, n: int, ttnt: int, e: int, d: int):
    output("_" * 50)
    rows = [
        ["-p", p],
        ["-q", q],
        ["-n", n],
        ["-ttnt", ttnt],
        ["-e", e],
        ["-e_inv", d]
    ]
    output_rows(rows)
    output("_" * 50)


def dig_sig_output(message: str, msg_hash: bytes, hash_int: int, result: str):
    output("Stepping through Digital Signature")
    rows = [
        ["-message", message],
        ["-hash", msg_hash],
        ["-hash_int", hash_int],
        ["-sig", result]

    ]
    output("_" * 50)
    output_rows(rows)
    output("_" * 50)
    output("")
    output("*" * 50)
    output("")


def dig_cert_output(info: str, signing_key: (int, int), signature: str):
    output("Stepping through Digital Certificate")
    rows = [
        ["-name+key", info],
        ["-auth_key", signing_key],
        ["-sig", signature]

    ]
    output("_" * 50)
    output_rows(rows)
    output("_" * 50)
    output("")
    output("*" * 50)
    output("")


def authentication_output(name: str, pub_key: (int, int), priv_key: (int, int), signing_key: (int, int),
                          verification_key: (int, int), certificate: str, verification_num: int, encrypted_num: int,
                          decrypted_num: int):
    output("Stepping through Authentication")
    rows = [
        ["-name", name],
        ["-send_pub", pub_key],
        ["-send_priv", priv_key],
        ["-auth_pub", verification_key],
        ["-auth_priv", signing_key],
        ["-certif", certificate],
        ["-verif_num", verification_num],
        ["-encrypted", encrypted_num],
        ["-decrypted", decrypted_num]
    ]
    output("_" * 50)
    output_rows(rows)
    output("_" * 50)
    output("")
    output("*" * 50)
    output("")
