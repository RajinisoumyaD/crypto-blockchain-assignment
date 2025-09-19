import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature


# ---------------- SHA-256 Hash Function ----------------
def sha256_hash():
    message = input("Enter a message to hash: ")
    hash_object = hashlib.sha256(message.encode())
    print("SHA-256 Hash:", hash_object.hexdigest())


# ---------------- Digital Signature Functions ----------------
def generate_keys():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    return private_key, public_key


def sign_message(private_key, message):
    signature = private_key.sign(
        message.encode(),
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    return signature


def verify_signature(public_key, message, signature):
    try:
        public_key.verify(
            signature,
            message.encode(),
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )
        return True
    except InvalidSignature:
        return False


def digital_signature_demo():
    private_key, public_key = generate_keys()
    message = input("Enter a message to sign: ")

    signature = sign_message(private_key, message)
    print("\n✅ Message signed successfully!")
    print("Signature (in bytes):", signature)

    print("\n🔎 Verifying signature...")
    if verify_signature(public_key, message, signature):
        print("✅ Signature is valid!")
    else:
        print("❌ Signature is invalid!")


# ---------------- Vehicle Registration System ----------------
vehicle_registry = {}


def register_vehicle():
    number_plate = input("Enter Vehicle Number Plate: ")
    if number_plate in vehicle_registry:
        print("❌ Error: Vehicle already registered with this number plate.")
        return

    owner = input("Enter Owner Name: ")
    model = input("Enter Vehicle Model: ")
    vehicle_registry[number_plate] = {"owner": owner, "model": model}
    print("✅ Vehicle registered successfully!")


def get_vehicle():
    number_plate = input("Enter Vehicle Number Plate to retrieve: ")
    if number_plate in vehicle_registry:
        details = vehicle_registry[number_plate]
        print(f"Owner: {details['owner']}, Model: {details['model']}")
    else:
        print("❌ Vehicle not found.")


# ---------------- Main Menu ----------------
def main():
    while True:
        print("\n===== Cryptography & Blockchain Fundamentals App =====")
        print("1. Generate SHA-256 Hash")
        print("2. Create & Verify Digital Signature")
        print("3. Register a Vehicle")
        print("4. Get Vehicle Details")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            sha256_hash()
        elif choice == "2":
            digital_signature_demo()
        elif choice == "3":
            register_vehicle()
        elif choice == "4":
            get_vehicle()
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
