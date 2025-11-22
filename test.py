import time
from blockchain import BlockChain

def test_blockchain():
    """Test 1: Mining blocks with difficulty 2"""
    print("="*70)
    print("Test 1: Mining blocks with difficulty 2")
    print("="*70)
    
    bc =BlockChain(difficulty=2)
    
    print("\nAdding Blocks to The blockchain...")
    bc.add_block("First Block Data")
    bc.add_block("Second Block Data")
    bc.add_block("Third Block Data")
    
    print("\nBlockchain created successfully !")
    
    return bc

def test_dispplay_chain(bc):
    """Test 2: Display the blockchain"""
    print("\n" + "="*70)
    print("TEST 2: Display Blockchain")
    print("="*70)
    
    bc.print_chain()
    print("\nBlockchain displayed successfully !")
    
def test_validate_chain(bc):
    """Test 3: Validate the blockchain"""
    print("\n" + "="*70)
    print("TEST 3: Validation - Legitimate Chain")
    print("="*70) 
    
    result = bc.is_chain_valid()
    if result:
        print("\nValidation PASSED: Chain is secure!")
        return True
    else:
        print("\nValidation FAILED: Chain is corrupted!")
        return False

def test_tampering_detection(bc):
    """Test 4: Tampering Detection"""
    print("\n" + "="*70)
    print("TEST 4: Tampering Detection")
    print("="*70)
    
    # Create new blockchain
    bc = BlockChain(difficulty=2)
    bc.add_block("Block 1 Data")
    bc.add_block("Block 2 Data")
    bc.add_block("Block 3 Data")
    
    # Show original validation
    print("\n--- Original Chain (Valid) ---")
    result_before = bc.is_chain_valid()
    
    # Tamper with data
    print("\nTampering with Block 2 data...")
    print(f"Original Data : '{bc.chain[2].data}'")
    original_hash = bc.chain[2].hash
    print(f"Original Hash : {original_hash}")

    
    
    bc.chain[2].data = "Tampered Data"
    print(f"Changed to : '{bc.chain[2].data}'")
    print(f"Hash is still: {bc.chain[2].hash[:16]}... (stored hash didn't change)")
    
    correct_hash = bc.chain[2].calculate_hash()
    print(f"But recalculated hash is: {correct_hash}... (different!)")
    # Validate after tampering
    print("\n--- Tampered Chain ---")
    result_after = bc.is_chain_valid()
    if result_before != result_after:
        print("\nTampering detected successfully!")
        return True
    else:
        print("\nTampering NOT detected!")
        return False

def test_different_difficulties():
    """Test 5: Different Difficulty Levels"""
    print("\n" + "="*70)
    print("TEST 5: Different Difficulty Levels")
    print("="*70)
    
    results = []
    for difficulty in [1, 3, 4]:
        print(f"\n--- Testing Difficulty: {difficulty} ---")
        
        bc_test = BlockChain(difficulty=difficulty)
        
        # Measue Mining Time
        start = time.time()
        bc_test.add_block("Test Block Data")
        end = time.time()
        
        mining_time = end - start
        nonce = bc_test.chain[1].nonce
        is_valid = bc_test.is_chain_valid()
        
        print(f"Mining time: {mining_time:.2f} seconds")
        print(f"Nonce value: {nonce}")
        print(f"Chain valid: {'✓ Yes' if is_valid else '✗ No'}")
        
        results.append({
            'difficulty': difficulty,
            'time': mining_time,
            'nonce': nonce,
            'valid': is_valid
        })
        # Summary
        print("\n--- Difficulty Comparison ---")
        for r in results:
            print(f"Difficulty {r['difficulty']}: Time={r['time']:.2f}s, Nonce={r['nonce']}, Valid={r['valid']}")
        
    return all(r['valid'] for r in results)
    

    
    
def run_all_tests():
    """Run all tests and display summary"""
    print("\n" + "="*70)
    print("MINI BLOCKCHAIN - COMPLETE TEST SUITE")
    print("="*70)
    
    tests_passed = 0
    tests_total = 5
    
    try:
        # Test 1 : Mining Blocks
        bc = test_blockchain()
        tests_passed += 1
        
        # Test 2 : Display Chain
        test_dispplay_chain(bc)
        tests_passed += 1
        
        # Test 3 : Validate Chain
        if test_validate_chain(bc):
            tests_passed += 1
        
        # Test 4 : Tampering Detection
        if test_tampering_detection(bc):
            tests_passed += 1
        
        # Test 5 : Different Difficulties
        if test_different_difficulties():
            tests_passed += 1
        
 
    except Exception as e:
        print(f"An error occurred during testing: {e}")
        import traceback
        traceback.print_exc()
    
    
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)   
    print(f"Tests Passed: {tests_passed} / {tests_total}")
    
    if tests_passed == tests_total:
        print("ALL TESTS PASSED SUCCESSFULLY!")
    else:
        print(f"{tests_total - tests_passed} test(s) failed.")
    
    print("="*70)
    
if __name__ == "__main__":
    run_all_tests()