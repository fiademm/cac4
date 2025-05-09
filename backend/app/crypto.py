def encrypt(data: str, policy: str) -> str:
    # Use Charm Crypto ABE scheme here
    return f"<ciphertext for {data} under {policy}>"

def decrypt(ciphertext: str, attributes: dict) -> str:
    # Use Charm Crypto ABE decryption here
    return f"<plaintext of {ciphertext} with attributes {attributes}>"