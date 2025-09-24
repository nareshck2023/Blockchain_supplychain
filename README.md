# Supply Chain Blockchain System

## 📌 Project Overview
This project simulates a **basic supply chain tracking system** using blockchain technology.  
It allows registering participants, creating products, transferring ownership, recording transactions,  
and tracing product history securely on a blockchain.

## 🚀 Features
- Register supply chain participants (with wallet addresses using public/private key pairs)
- Create products with unique IDs
- Transfer product ownership securely (signed with private key)
- Mine blocks with Proof-of-Work (PoW)
- Check full product history (trace origin to customer)
- Verify blockchain integrity

## 🛠️ Installation
1. Clone this repository or unzip the provided project folder.
2. Install required dependencies:
   ```bash
   pip install ecdsa
   ```

## ▶️ Usage
Run the script:
```bash
python supplychain_blockchain.py
```

### Example Workflow:
- Manufacturer creates a product and transfers to Distributor
- Distributor transfers to Retailer
- Retailer transfers to Customer
- Blockchain records each transaction securely
- Query blockchain for product history

### Example Output:
```text
Product history: [
  {'product_id': 'P001', 'sender': 'ManufacturerAddress', 'recipient': 'DistributorAddress', 'signature': '...'},
  {'product_id': 'P001', 'sender': 'DistributorAddress', 'recipient': 'RetailerAddress', 'signature': '...'},
  {'product_id': 'P001', 'sender': 'RetailerAddress', 'recipient': 'CustomerAddress', 'signature': '...'}
]
Blockchain valid? True
```

## 📦 Project Structure
```
supplychain_blockchain_project/
│── supplychain_blockchain.py
│── README.md
│── requirements.txt
│── .gitignore
```

## 🔧 Potential Improvements
- Implement a proper product registration mechanism
- Add participant authentication & authorization
- Create a Flask/Django API for real-world use
- Add front-end for visualization of supply chain paths
- Implement distributed consensus algorithm (e.g., Proof-of-Stake)

## 🖥️ GitHub Setup Instructions
1. Initialize git repository:
   ```bash
   git init
   ```
2. Add all files:
   ```bash
   git add .
   ```
3. Commit changes:
   ```bash
   git commit -m "Initial commit - Supply Chain Blockchain System"
   ```
4. Create a GitHub repository from your GitHub account.
5. Link remote repository:
   ```bash
   git remote add origin https://github.com/YourUsername/supplychain_blockchain.git
   ```
6. Push code:
   ```bash
   git branch -M main
   git push -u origin main
   ```

---
✅ Your project is now ready to be uploaded to GitHub!
