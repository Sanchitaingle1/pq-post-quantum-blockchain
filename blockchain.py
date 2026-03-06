import json
import os
import time
import hashlib


class Blockchain:

    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.difficulty = 4
        self.attack_index = 0
        self.load_chain()

    # ---------------- HASH ----------------

    def calculate_hash(self, block):

        block_copy = block.copy()

        if "hash" in block_copy:
            del block_copy["hash"]

        block_string = json.dumps(block_copy, sort_keys=True).encode()

        return hashlib.sha3_256(block_string).hexdigest()

    # ---------------- GENESIS ----------------

    def create_genesis_block(self):

        block = {
            "index": 0,
            "transactions": [],
            "timestamp": time.time(),
            "previous_hash": "0",
            "nonce": 0
        }

        block["hash"] = self.calculate_hash(block)

        return block

    # ---------------- ADD TRANSACTION ----------------

    def add_transaction(self, sender, receiver, amount):

        tx = {
            "sender": sender,
            "receiver": receiver,
            "amount": amount
        }

        self.pending_transactions.append(tx)

    # ---------------- MINE BLOCK ----------------

    def mine_block(self):

        if not self.pending_transactions:
            return None

        block = {
            "index": len(self.chain),
            "transactions": self.pending_transactions,
            "timestamp": time.time(),
            "previous_hash": self.chain[-1]["hash"],
            "nonce": 0
        }

        while True:

            hash_value = self.calculate_hash(block)

            if hash_value.startswith("0" * self.difficulty):

                block["hash"] = hash_value
                break

            block["nonce"] += 1

        self.chain.append(block)

        self.pending_transactions = []

        self.save_chain()

        return block

    # ---------------- VALIDATE CHAIN ----------------

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i-1]

            block_copy = current.copy()
            stored_hash = block_copy.pop("hash")

            recalculated_hash = hashlib.sha3_256(
                json.dumps(block_copy, sort_keys=True).encode()
            ).hexdigest()

            if stored_hash != recalculated_hash:
                return False

            if current["previous_hash"] != previous["hash"]:
                return False

        return True

    # ---------------- ATTACK SIMULATION ----------------

    def quantum_attack(self):

        if len(self.chain) < 2:
            print("Not enough blocks to attack")
            return

        attacks = [
            "tamper_transaction",
            "double_spend",
            "hash_corruption",
            "previous_hash_attack"
        ]

        attack_type = attacks[self.attack_index]

        self.attack_index = (self.attack_index + 1) % len(attacks)

        block = self.chain[1]

        print("⚡ Quantum attacker executing:", attack_type)

        if attack_type == "tamper_transaction":

            if block["transactions"]:
                block["transactions"][0]["amount"] = 9999

        elif attack_type == "double_spend":

            if block["transactions"]:
                tx = block["transactions"][0]
                block["transactions"].append(tx)

        elif attack_type == "hash_corruption":

            block["hash"] = "CORRUPTED_HASH"

        elif attack_type == "previous_hash_attack":

            block["previous_hash"] = "FAKE_HASH"

        print("⚠ Attack applied")

    # ---------------- SAVE ----------------

    def save_chain(self):

        with open("chain.json", "w") as f:
            json.dump(self.chain, f, indent=4)

    # ---------------- LOAD ----------------

    def load_chain(self):

        if os.path.exists("chain.json"):

            with open("chain.json", "r") as f:
                self.chain = json.load(f)

        else:

            genesis = self.create_genesis_block()

            self.chain.append(genesis)

            self.save_chain()