import json
import sys

def test_json_transform():
    """Test the JSON transformation output"""
    
    # Read the output file
    with open('/app/output.json', 'r') as f:
        output = json.load(f)
    
    # Test 1: Output should be a list
    assert isinstance(output, list), "Output should be a JSON array"
    
    # Test 2: Should have 4 users
    assert len(output) == 4, f"Expected 4 users, got {len(output)}"
    
    # Test 3: Check correct fields are present
    required_fields = {"id", "name", "email", "age"}
    for user in output:
        assert isinstance(user, dict), "Each user should be a dictionary"
        assert set(user.keys()) == required_fields, f"User should have exactly these fields: {required_fields}"
    
    # Test 4: Verify sorting by name (alphabetical order)
    names = [user["name"] for user in output]
    expected_order = ["Alice Smith", "Bob Johnson", "Charlie Brown", "John Doe"]
    assert names == expected_order, f"Users not sorted correctly. Got {names}, expected {expected_order}"
    
    # Test 5: Verify data integrity
    name_to_user = {user["name"]: user for user in output}
    
    assert name_to_user["Alice Smith"]["id"] == "u2"
    assert name_to_user["Alice Smith"]["age"] == 28
    assert name_to_user["Alice Smith"]["email"] == "alice@example.com"
    
    assert name_to_user["John Doe"]["id"] == "u1"
    assert name_to_user["John Doe"]["age"] == 30
    
    assert name_to_user["Charlie Brown"]["id"] == "u3"
    assert name_to_user["Charlie Brown"]["age"] == 35
    
    assert name_to_user["Bob Johnson"]["id"] == "u4"
    assert name_to_user["Bob Johnson"]["age"] == 32
    
    # Test 6: No extra fields should be present
    for user in output:
        for key in user:
            assert key in required_fields, f"Unexpected field '{key}' in user"
    
    print("✓ All tests passed!")
    return True

if __name__ == "__main__":
    try:
        test_json_transform()
        sys.exit(0)
    except AssertionError as e:
        print(f"✗ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
