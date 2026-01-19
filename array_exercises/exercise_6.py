"""
Exercise 6: Given a list and a value input from the keyboard, count how many times the value appears in the list.
"""

def count_occurrences(lst, value):
    """
    Count how many times a value appears in the list.
    
    Args:
        lst: A list to search in
        value: Value to count
    
    Returns:
        Number of occurrences of the value in the list
    """
    count = 0
    for item in lst:
        if item == value:
            count += 1
    return count

# Alternative implementation using built-in count method
def count_occurrences_builtin(lst, value):
    """
    Count how many times a value appears in the list using built-in count method.
    
    Args:
        lst: A list to search in
        value: Value to count
    
    Returns:
        Number of occurrences of the value in the list
    """
    return lst.count(value)

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 3, 3, 5]
    search_value = 3
    occurrences = count_occurrences(sample_list, search_value)
    print(f"Number of occurrences of {search_value} in {sample_list}: {occurrences}")
    
    search_value = 10
    occurrences = count_occurrences(sample_list, search_value)
    print(f"Number of occurrences of {search_value} in {sample_list}: {occurrences}")
    
    # Additional test cases
    print(f"\nNumber of occurrences of 'hello' in ['hello', 'world', 'hello', 'hello']: {count_occurrences(['hello', 'world', 'hello', 'hello'], 'hello')}")
    print(f"Number of occurrences of 'python' in ['hello', 'world']: {count_occurrences(['hello', 'world'], 'python')}")
    print(f"Number of occurrences of 2 in []: {count_occurrences([], 2)}")