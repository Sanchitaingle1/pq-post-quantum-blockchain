# 🔐 Post-Quantum Secure Blockchain (Flask Implementation)

A futuristic blockchain implementation demonstrating post-quantum cryptographic concepts with quantum attack simulation.

---

## 🚀 Features

- SHA-3 based hashing (quantum-resistant)
- Simulated lattice-style digital signatures
- Proof-of-Work mining
- Chain validation
- Quantum attack simulation
- Professional Flask web interface

---

## 🧠 Technologies Used

- Python 3
- Flask
- SHA3-256 & SHA3-512
- Post-Quantum Cryptography Concepts

---

## ⚛️ Why Post-Quantum?

Classical cryptography like RSA and ECC can be broken by quantum computers using Shor’s Algorithm.

This project demonstrates quantum-resistant principles using:
- SHA-3 hashing (sponge construction)
- Lattice-style signature simulation

---

## 🔗 How It Works

1. User submits transaction.
2. Transaction is signed using SHA3-512.
3. Block is mined using Proof-of-Work.
4. Block is added to chain.
5. Chain validity is continuously verified.
6. Quantum attack simulation demonstrates tampering detection.

---

## 🛠 Installation

```bash
git clone https://github.com/YOUR_USERNAME/pq-post-quantum-blockchain.git
cd pq-post-quantum-blockchain
pip install -r requirements.txt
python app.py