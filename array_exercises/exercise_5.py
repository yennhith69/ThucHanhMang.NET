"""
Exercise 5: Given a list and a value input from the keyboard, check if the value exists in the list.
If it does, return the last index (position) where it appears.
"""

def find_last_index(lst, value):
    """
    Find the last index of a value in the list.
    
    Args:
        lst: A list to search in
        value: Value to search for
    
    Returns:
        Last index where the value appears, or -1 if not found
    """
    for i in range(len(lst) - 1, -1, -1):
        if lst[i] == value:
            return i
    return -1

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 3, 5]
    search_value = 3
    index = find_last_index(sample_list, search_value)
    print(f"Last index of {search_value} in {sample_list}: {index}")
    
    search_value = 10
    index = find_last_index(sample_list, search_value)
    print(f"Last index of {search_value} in {sample_list}: {index}")
    
    # Additional test cases
    print(f"\nLast index of 'hello' in ['hello', 'world', 'hello']: {find_last_index(['hello', 'world', 'hello'], 'hello')}")
    print(f"Last index of 'python' in ['hello', 'world']: {find_last_index(['hello', 'world'], 'python')}")
    print(f"Last index of 2 in []: {find_last_index([], 2)}")