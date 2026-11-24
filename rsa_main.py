from RSA.CSC364_Final import rsa_output
from rsa_core import *
from rsa_prereqs import *
from rsa_output import *
from rsa_applications import *
import rsa_output


def main():
    rsa_output.output_file = open("rsa_trace.txt", "w")

    output("Starting RSA main program")
    output("*" * 50)
    output("")

    output("Generating keypair for Certificate Authority")
    authority_keys = key_gen(128)

    output("")
    output("Public key is: " + str(authority_keys[0]))
    output("Private key is: " + str(authority_keys[1]))
    output("")

    output("*" * 50)
    output("")

    output("Generating keypair for sender, Alice")
    alice_keys = key_gen(32)

    output("")
    output("Public key for Alice is: " + str(alice_keys[0]))
    output("Private key for Alice is: " + str(alice_keys[1]))
    output("")

    output("*" * 50)
    output("")

    output("Stepping through mock-applictions")
    output("*" * 50)
    output("")

    result = authentication("Alice", alice_keys[0], alice_keys[1], authority_keys[1], authority_keys[0])

    output("Authentication successful: " + str(result))


if __name__ == "__main__":
    main()
