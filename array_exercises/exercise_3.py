"""
Exercise 3: Given a list and a value input from the keyboard, determine whether the value exists in the list.
"""

def check_value_exists(lst, value):
    """
    Check if a value exists in the list.
    
    Args:
        lst: A list to search in
        value: Value to search for
    
    Returns:
        Boolean indicating whether the value exists in the list
    """
    return value in lst

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]
    search_value = 3
    exists = check_value_exists(sample_list, search_value)
    print(f"Value {search_value} exists in {sample_list}: {exists}")
    
    search_value = 10
    exists = check_value_exists(sample_list, search_value)
    print(f"Value {search_value} exists in {sample_list}: {exists}")
    
    # Additional test cases
    print(f"\nValue 'hello' exists in ['hello', 'world']: {check_value_exists(['hello', 'world'], 'hello')}")
    print(f"Value 'python' exists in ['hello', 'world']: {check_value_exists(['hello', 'world'], 'python')}")
    print(f"Value 0 exists in []: {check_value_exists([], 0)}")