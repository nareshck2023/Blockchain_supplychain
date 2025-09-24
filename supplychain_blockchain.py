import hashlib
import json
import time
from ecdsa import SigningKey, VerifyingKey, NIST384p

class Participant:
    def __init__(self, name):
        self.name = name
        self.private_key = SigningKey.generate(curve=NIST384p)
        self.public_key = self.private_key.get_verifying_key()

    def sign(self, message):
        return self.private_key.sign(message.encode())

    def get_address(self):
        return self.public_key.to_string().hex()

class Transaction:
    def __init__(self, product_id, sender, recipient, signature):
        self.product_id = product_id
        self.sender = sender
        self.recipient = recipient
        self.signature = signature

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "sender": self.sender,
            "recipient": self.recipient,
            "signature": self.signature.hex()
        }

    @staticmethod
    def verify(transaction, verifying_key):
        message = f"{transaction.product_id}:{transaction.sender}:{transaction.recipient}"
        try:
            return verifying_key.verify(bytes.fromhex(transaction.signature.hex()), message.encode())
        except:
            return False

class Block:
    def __init__(self, index, previous_hash, transactions, timestamp=None, nonce=0):
        self.index = index
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.timestamp = timestamp or time.time()
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "previous_hash": self.previous_hash,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        prefix = "0" * difficulty
        while not self.hash.startswith(prefix):
            self.nonce += 1
            self.hash = self.calculate_hash()

class Blockchain:
    def __init__(self, difficulty=3):
        self.chain = [self.create_genesis_block()]
        self.difficulty = difficulty
        self.pending_transactions = []

    def create_genesis_block(self):
        return Block(0, "0", [], time.time())

    def get_latest_block(self):
        return self.chain[-1]

    def add_transaction(self, transaction):
        self.pending_transactions.append(transaction)

    def mine_pending_transactions(self):
        block = Block(len(self.chain), self.get_latest_block().hash, self.pending_transactions)
        block.mine_block(self.difficulty)
        self.chain.append(block)
        self.pending_transactions = []

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True

    def trace_product(self, product_id):
        history = []
        for block in self.chain:
            for tx in block.transactions:
                if tx.product_id == product_id:
                    history.append(tx.to_dict())
        return history

if __name__ == "__main__":
    # Example usage
    manufacturer = Participant("Manufacturer")
    distributor = Participant("Distributor")
    retailer = Participant("Retailer")
    customer = Participant("Customer")

    blockchain = Blockchain()

    # Manufacturer creates a product and transfers to distributor
    product_id = "P001"
    message = f"{product_id}:{manufacturer.get_address()}:{distributor.get_address()}"
    signature = manufacturer.sign(message)
    tx1 = Transaction(product_id, manufacturer.get_address(), distributor.get_address(), signature)
    blockchain.add_transaction(tx1)
    blockchain.mine_pending_transactions()

    # Distributor transfers to retailer
    message = f"{product_id}:{distributor.get_address()}:{retailer.get_address()}"
    signature = distributor.sign(message)
    tx2 = Transaction(product_id, distributor.get_address(), retailer.get_address(), signature)
    blockchain.add_transaction(tx2)
    blockchain.mine_pending_transactions()

    # Retailer transfers to customer
    message = f"{product_id}:{retailer.get_address()}:{customer.get_address()}"
    signature = retailer.sign(message)
    tx3 = Transaction(product_id, retailer.get_address(), customer.get_address(), signature)
    blockchain.add_transaction(tx3)
    blockchain.mine_pending_transactions()

    print("Product history:", blockchain.trace_product("P001"))
    print("Blockchain valid?", blockchain.is_chain_valid())
