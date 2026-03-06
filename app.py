from flask import Flask, render_template, request, redirect, url_for
from blockchain.blockchain import Blockchain
import random

app = Flask(__name__)

# initialize blockchain
blockchain = Blockchain()


# -------------------------
# HOME PAGE
# -------------------------


@app.route("/")
def home():
    return render_template("index.html", blockchain=blockchain)

# -------------------------
# ADD TRANSACTION + MINE
# -------------------------
@app.route("/add_transaction", methods=["POST"])
def add_transaction():

    sender = request.form["sender"]
    receiver = request.form["receiver"]
    amount = request.form["amount"]

    blockchain.add_transaction(sender, receiver, amount)

    # mine block immediately
    blockchain.add_block()

    return redirect("/explorer")

@app.route("/mining")
def mining():
    return render_template("mining.html")


# -------------------------
# BLOCKCHAIN EXPLORER
# -------------------------
@app.route("/explorer")
def explorer():

    return render_template(
        "blockchain.html",
        chain=blockchain.chain
    )


# -------------------------
# SINGLE BLOCK DETAILS
# -------------------------
@app.route("/block/<int:index>")
def block(index):

    if index < len(blockchain.chain):

        block = blockchain.chain[index]

        return render_template(
            "block.html",
            block=block
        )

    return "Block not found"



# -------------------------
# ANALYTICS DASHBOARD
# -------------------------
@app.route("/analytics")
def analytics():

    totals = {}

    for block in blockchain.chain:

        for tx in block.transactions:

            try:
                amount = float(tx.amount)
            except:
                continue   # skip invalid amounts

            sender = tx.sender

            totals[sender] = totals.get(sender, 0) + amount

    return render_template(
        "analytics.html",
        totals=totals
    )

# -------------------------
# PQ CRYPTO BENCHMARK
# -------------------------
def simulate_benchmark():

    algorithms = ["Dilithium", "Falcon"]
    results = []

    for algo in algorithms:

        sign_time = round(random.uniform(0.002, 0.006), 4)
        verify_time = round(random.uniform(0.001, 0.004), 4)

        if algo == "Dilithium":
            sig_size = "2.7 KB"
        else:
            sig_size = "666 B"

        results.append({
            "algo": algo,
            "sign": sign_time,
            "verify": verify_time,
            "size": sig_size
        })

    return results

@app.route("/wallets")
def wallets():

    balances = {}

    for block in blockchain.chain:

        for tx in block.transactions:

            try:
                amount = float(tx.amount)
            except:
                continue   # skip invalid amounts

            sender = tx.sender
            receiver = tx.receiver

            balances[sender] = balances.get(sender, 0) - amount
            balances[receiver] = balances.get(receiver, 0) + amount

    return render_template(
        "wallets.html",
        balances=balances
    )


@app.route("/performance")
def performance():

    data = simulate_benchmark()

    return render_template(
        "performance.html",
        data=data
    )

@app.route("/attack")
def attack():

    blockchain.quantum_attack()

    return "⚠ Quantum attack attempted! Check blockchain validity."

@app.route("/reset")
def reset():

    import os

    if os.path.exists("chain.json"):
        os.remove("chain.json")

    global blockchain
    blockchain = Blockchain()

    return "Blockchain reset to Genesis block"


@app.route("/verify")
def verify():

    valid = blockchain.is_chain_valid()

    if valid:
        return "✅ Blockchain is secure and valid"
    else:
        return "❌ Blockchain has been tampered!"
    
    
@app.route("/mine")
def mine():

    blockchain.add_block()

    return redirect("/explorer")

@app.route("/chain_visual")
def chain_visual():
    return render_template(
        "chain_visual.html",
        chain=blockchain.chain
    )

@app.route("/attack_visual")
def attack_visual():

    blockchain.quantum_attack()

    return render_template("attack.html")



# -------------------------
# RUN SERVER
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
    
