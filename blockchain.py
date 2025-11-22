import time
import hashlib
from datetime import datetime


# Build The Block class
class Block:
    """A single block in the blockchain"""
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
        
    def calculate_hash(self):
        """Calculate the hash of the block"""
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
# Build the Blockchain class  
class BlockChain:
    def __init__(self, difficulty=1):
        self.chain = []
        self.difficulty = difficulty
        
        genesis_block = self.create_genesis_block()
        self.chain.append(genesis_block)
        
    def create_genesis_block(self):
        """Create the first block in the bkockchain"""
        return Block(0, time.time(), "Genesis Block", "0")
    
    def get_last_block(self):
        """Get the latest block in the chain"""
        return self.chain[-1]
    
    def add_block(self, info):
        """Add a new block to the blockchain after mining it"""
        latest_block = self.get_last_block()
        new_block = Block(
            index= latest_block.index + 1,
            timestamp= time.time(),
            data= info,
            previous_hash= latest_block.hash,
        )
        
        # Mine the block (solve the puzzle)
        self.mine_block(new_block)
        
        # Add it to the chain
        self.chain.append(new_block)
    
    
    def mine_block(self, block):
        """Solve the puzzle by finidng the right nonce"""
        target = "0" * self.difficulty
        while block.hash[:self.difficulty] != target:
            block.nonce += 1
            block.hash = block.calculate_hash()
        print(f"Done ! Nonce: {block.nonce}, Hash: {block.hash}")
        
    
    def format_timestamp(self, timestamp):
        """Convert timestamp to  YYYY-MM-DD HH:MM:SS format"""
        return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        
        
    def is_chain_valid(self):
        """Check if the entire chain is legitimate"""
        print("\n--- VALIDATING BLOCKCHAIN ---")
        
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check 1: Hash hasn't been forged
            temp_hash = current_block.calculate_hash()
            if current_block.hash != temp_hash:
                print(f"Block {i}: Hash doesn't match (data was tampered with)")
                print(f"   Stored Hash: {current_block.hash}")
                print(f"   Recalculated Hash: {temp_hash}")
                return False
            
            # Check 2: Chain is properly linked
            if current_block.previous_hash != previous_block.hash:
                print(f"Block {i}: Previous hash doesn't match (chain is broken)")
                return False
            
            # Check 3: Block was mined legitimately
            if current_block.hash[:self.difficulty] != "0" * self.difficulty:
                print(f"Block {i}: Block was not mined legitimately")
                return False
        
        print("All blocks are valid! Blockchain is secure!")
        return True
    
    def print_chain(self):
        """Display the entire blockchain"""
        print("\n" + "="*70)
        print("BLOKCHAIN")
        print("="*70)
        for block in self.chain:
            print(f"\nBlock #{block.index}")
            print(f"Timestamp      : {self.format_timestamp(block.timestamp)}")
            print(f"Data           : {block.data}")
            print(f"Previous Hash  : {block.previous_hash}")
            print(f"Hash           : {block.hash}")
            print(f"Nonce          : {block.nonce}")
        print("\n" + "="*70)


