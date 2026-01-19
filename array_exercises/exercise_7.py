"""
Exercise 7: Given a list and a value input from the keyboard, if the value exists, remove its first occurrence from the list.
"""

def remove_first_occurrence(lst, value):
    """
    Remove the first occurrence of a value from the list if it exists.
    
    Args:
        lst: A list to modify
        value: Value to remove
    
    Returns:
        Modified list with the first occurrence of the value removed, or original list if value not found
    """
    new_list = lst.copy()  # Create a copy to avoid modifying the original
    try:
        new_list.remove(value)
        return new_list
    except ValueError:
        return new_list

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 3, 5]
    value_to_remove = 3
    result = remove_first_occurrence(sample_list, value_to_remove)
    print(f"Original list: {sample_list}")
    print(f"After removing first occurrence of {value_to_remove}: {result}")
    
    value_to_remove = 10
    result = remove_first_occurrence(sample_list, value_to_remove)
    print(f"\nOriginal list: {sample_list}")
    print(f"After trying to remove {value_to_remove} (not in list): {result}")
    
    # Additional test cases
    print(f"\nRemoving 'hello' from ['hello', 'world', 'hello']: {remove_first_occurrence(['hello', 'world', 'hello'], 'hello')}")
    print(f"Removing 'python' from ['hello', 'world']: {remove_first_occurrence(['hello', 'world'], 'python')}")
    print(f"Removing 2 from []: {remove_first_occurrence([], 2)}")