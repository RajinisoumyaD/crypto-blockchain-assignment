# 🔐 Cryptography & Blockchain Fundamentals App

## 📌 Objective
A menu-driven Python console application to demonstrate **fundamental concepts of cryptography and blockchain**. This project provides hands-on learning with SHA-256 hashing, digital signatures, and a simple blockchain-inspired vehicle registration system.

## 🚀 Features

### 1. SHA-256 Hashing
- **Input:** Any text message.
- **Output:** SHA-256 hash of the message.

### 2. Digital Signature (RSA)
- Generate a public–private RSA key pair.
- Sign a message with the private key.
- Verify signatures with the public key.

### 3. Vehicle Registration System
- **Register vehicles** with:
  - Number Plate
  - Owner Name
  - Model
- **Search** for vehicle details by Number Plate.
- **Duplicate prevention:** Ensures unique number plates.
- **Error handling:** Displays a message if a vehicle is not found.

---

## 🗂 Project Structure

```
crypto-blockchain-assignment/
│
├── crypto_blockchain_assignment.py    # Main application code
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

---

## 🖥 Sample Menu

```
===== Cryptography & Blockchain Fundamentals App =====
1. Generate SHA-256 Hash
2. Create & Verify Digital Signature
3. Register a Vehicle
4. Get Vehicle Details
5. Exit
Enter your choice (1-5):
```

---

## 🔧 Technologies Used

- Python 3
- `cryptography` library for digital signatures
- `hashlib` for SHA-256 hashing

---

## 👩‍💻 Author

**Rajinisoumya**

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
