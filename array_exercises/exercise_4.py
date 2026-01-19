"""
Exercise 4: Given a list and a value input from the keyboard, check if the value exists in the list.
If it does, return the first index (position) where it appears.
"""

def find_first_index(lst, value):
    """
    Find the first index of a value in the list.
    
    Args:
        lst: A list to search in
        value: Value to search for
    
    Returns:
        First index where the value appears, or -1 if not found
    """
    try:
        return lst.index(value)
    except ValueError:
        return -1

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 3, 5]
    search_value = 3
    index = find_first_index(sample_list, search_value)
    print(f"First index of {search_value} in {sample_list}: {index}")
    
    search_value = 10
    index = find_first_index(sample_list, search_value)
    print(f"First index of {search_value} in {sample_list}: {index}")
    
    # Additional test cases
    print(f"\nFirst index of 'world' in ['hello', 'world', 'hello']: {find_first_index(['hello', 'world', 'hello'], 'world')}")
    print(f"First index of 'python' in ['hello', 'world']: {find_first_index(['hello', 'world'], 'python')}")
    print(f"First index of 2 in []: {find_first_index([], 2)}")