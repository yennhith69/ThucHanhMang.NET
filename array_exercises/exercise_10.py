"""
Exercise 10: Given a list, reverse it and print the result.
"""

def reverse_list(lst):
    """
    Reverse a list and return the result.
    
    Args:
        lst: A list to reverse
    
    Returns:
        Reversed list
    """
    return lst[::-1]

# Alternative implementation using reversed() function
def reverse_list_reversed(lst):
    """
    Reverse a list using the reversed() function and return the result.
    
    Args:
        lst: A list to reverse
    
    Returns:
        Reversed list
    """
    return list(reversed(lst))

# Alternative implementation using a loop
def reverse_list_loop(lst):
    """
    Reverse a list using a loop and return the result.
    
    Args:
        lst: A list to reverse
    
    Returns:
        Reversed list
    """
    reversed_lst = []
    for i in range(len(lst) - 1, -1, -1):
        reversed_lst.append(lst[i])
    return reversed_lst

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]
    result = reverse_list(sample_list)
    print(f"Original list: {sample_list}")
    print(f"Reversed list: {result}")
    
    # Additional test cases
    print(f"\nReversing ['a', 'b', 'c', 'd']: {reverse_list(['a', 'b', 'c', 'd'])}")
    print(f"Reversing []: {reverse_list([])}")
    print(f"Reversing [42]: {reverse_list([42])}")
    print(f"Reversing [1, 'hello', 3.14, True]: {reverse_list([1, 'hello', 3.14, True])}")