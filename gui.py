import tkinter as tk
from tkinter import messagebox

from blockchain.blockchain import Blockchain
from blockchain.transaction import Transaction

# Initialize blockchain
blockchain = Blockchain()
pending_transactions = []

# Functions
def create_transaction():
    sender = sender_entry.get()
    receiver = receiver_entry.get()
    amount = amount_entry.get()

    if not sender or not receiver or not amount:
        messagebox.showerror("Error", "All fields required")
        return

    tx = Transaction(sender, receiver, amount)
    tx.sign_transaction()

    valid = tx.verify_transaction()

    if valid:
        pending_transactions.append(tx)
        messagebox.showinfo("Success", "Transaction signed & verified")
    else:
        messagebox.showerror("Error", "Invalid transaction")

def add_block():
    if not pending_transactions:
        messagebox.showerror("Error", "No transactions to add")
        return

    blockchain.add_block(pending_transactions.copy())
    pending_transactions.clear()

    messagebox.showinfo("Block Added",
                        f"Blockchain length: {len(blockchain.chain)}")

def show_latest_block():
    block = blockchain.chain[-1]
    messagebox.showinfo("Latest Block",
                        f"Index: {block.index}\nHash: {block.block_hash}")


# GUI Window
root = tk.Tk()
root.title("Post-Quantum Blockchain GUI")
root.geometry("400x350")

# Labels
tk.Label(root, text="Sender").pack()
sender_entry = tk.Entry(root)
sender_entry.pack()

tk.Label(root, text="Receiver").pack()
receiver_entry = tk.Entry(root)
receiver_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

# Buttons
tk.Button(root, text="Create & Sign Transaction",
          command=create_transaction).pack(pady=10)

tk.Button(root, text="Add Block",
          command=add_block).pack(pady=10)

tk.Button(root, text="Show Latest Block",
          command=show_latest_block).pack(pady=10)

# Run GUI
root.mainloop()