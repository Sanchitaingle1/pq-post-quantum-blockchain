from blockchain.blockchain import Blockchain
from blockchain.transaction import Transaction
from pqcrypto.pq_sign import generate_keypair, sign_data, verify_signature

def main():
    pq_blockchain = Blockchain()

    # Generate PQ keys for Alice
    public_key, private_key = generate_keypair()

    # Create transactions
    t1 = Transaction("Alice", "Bob", 50)
    t2 = Transaction("Bob", "Charlie", 25)
    t3 = Transaction("Charlie", "Dave", 10)

    # Sign transactions
    t1.signature = sign_data(private_key, t1)
    t2.signature = sign_data(private_key, t2)
    t3.signature = sign_data(private_key, t3)

    # Verify before adding
    if verify_signature(public_key, t1, t1.signature) and verify_signature(public_key, t2, t2.signature):
        pq_blockchain.add_block([t1, t2])
        print("Block 1 added (PQ verified)")
    else:
        print("Block 1 rejected ❌")

    if verify_signature(public_key, t3, t3.signature):
        pq_blockchain.add_block([t3])
        print("Block 2 added (PQ verified)")
    else:
        print("Block 2 rejected ❌")

    # Display blockchain
    pq_blockchain.display_chain()

if __name__ == "__main__":
    main()