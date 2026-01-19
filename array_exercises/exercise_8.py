"""
Exercise 8: Given a list and a value input from the keyboard, remove all occurrences of that value from the list.
"""

def remove_all_occurrences(lst, value):
    """
    Remove all occurrences of a value from the list.
    
    Args:
        lst: A list to modify
        value: Value to remove
    
    Returns:
        New list with all occurrences of the value removed
    """
    return [item for item in lst if item != value]

# Alternative implementation using a loop
def remove_all_occurrences_loop(lst, value):
    """
    Remove all occurrences of a value from the list using a loop.
    
    Args:
        lst: A list to modify
        value: Value to remove
    
    Returns:
        New list with all occurrences of the value removed
    """
    new_list = []
    for item in lst:
        if item != value:
            new_list.append(item)
    return new_list

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 3, 3, 5]
    value_to_remove = 3
    result = remove_all_occurrences(sample_list, value_to_remove)
    print(f"Original list: {sample_list}")
    print(f"After removing all occurrences of {value_to_remove}: {result}")
    
    value_to_remove = 10
    result = remove_all_occurrences(sample_list, value_to_remove)
    print(f"\nOriginal list: {sample_list}")
    print(f"After trying to remove {value_to_remove} (not in list): {result}")
    
    # Additional test cases
    print(f"\nRemoving all 'hello' from ['hello', 'world', 'hello', 'test', 'hello']: {remove_all_occurrences(['hello', 'world', 'hello', 'test', 'hello'], 'hello')}")
    print(f"Removing all 'python' from ['hello', 'world']: {remove_all_occurrences(['hello', 'world'], 'python')}")
    print(f"Removing all 2 from []: {remove_all_occurrences([], 2)}")