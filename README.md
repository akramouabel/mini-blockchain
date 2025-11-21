# Mini Blockchain Implementation

A fully functional blockchain implementation in Python demonstrating hashing, mining, and chain validation.

## Features

✅ **SHA-256 Hashing** - Cryptographic security  
✅ **Proof-of-Work Mining** - Adjustable difficulty  
✅ **Chain Validation** - Detects tampering  
✅ **No External Dependencies** - Uses only Python built-ins  

## How It Works

### 1. Blocks
Each block contains:
- Index: Position in the chain
- Timestamp: When it was created
- Data: Transaction information
- Previous Hash: Reference to previous block
- Nonce: Number used in mining
- Hash: Unique fingerprint

### 2. Mining
Finding a nonce that produces a hash starting with N zeros (difficulty level)

### 3. Validation
Three-layer security check:
1. Hash integrity (data hasn't changed)
2. Link integrity (proper blockchain linking)
3. Mining legitimacy (proper difficulty met)

## Usage
```python
from blockchain import BlockChain

# Create blockchain
bc = BlockChain()

# Add blocks
bc.add_block("Alice sends 10 BTC to Bob")
bc.add_block("Bob sends 5 BTC to Charlie")

# Display chain
bc.print_chain()

# Validate
bc.is_chain_valid()  # Returns True if valid
```

## Results

- **Mining**: Successfully mines blocks with adjustable difficulty
- **Security**: Detects any tampering attempts
- **Performance**: Quick mining times for testing
- **Validation**: 100% accurate chain verification
