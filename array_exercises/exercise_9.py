"""
Exercise 9: Given a list, return a new list containing only the unique elements (no duplicates).
"""

def get_unique_elements(lst):
    """
    Return a new list containing only the unique elements (no duplicates).
    
    Args:
        lst: A list
    
    Returns:
        New list with unique elements
    """
    # Using a set to track seen elements while preserving order
    seen = set()
    unique_list = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            unique_list.append(item)
    return unique_list

# Alternative implementation using dict.fromkeys() to preserve order (Python 3.7+)
def get_unique_elements_dict(lst):
    """
    Return a new list containing only the unique elements (no duplicates) using dict.fromkeys().
    
    Args:
        lst: A list
    
    Returns:
        New list with unique elements
    """
    return list(dict.fromkeys(lst))

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 2, 4, 3, 5, 1]
    result = get_unique_elements(sample_list)
    print(f"Original list: {sample_list}")
    print(f"Unique elements: {result}")
    
    # Additional test cases
    print(f"\nUnique elements in [1, 1, 1]: {get_unique_elements([1, 1, 1])}")
    print(f"Unique elements in ['a', 'b', 'a', 'c', 'b']: {get_unique_elements(['a', 'b', 'a', 'c', 'b'])}")
    print(f"Unique elements in []: {get_unique_elements([])}")
    print(f"Unique elements in [1, 2, 3, 4, 5]: {get_unique_elements([1, 2, 3, 4, 5])}")