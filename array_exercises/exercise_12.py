"""
Exercise 12: Given a list of numbers, sort the elements in descending order.
"""

def sort_descending(lst):
    """
    Sort a list of numbers in descending order.
    
    Args:
        lst: A list of numbers
    
    Returns:
        New list sorted in descending order
    """
    return sorted(lst, reverse=True)

# Alternative implementation by sorting in ascending then reversing
def sort_descending_reverse(lst):
    """
    Sort a list of numbers in descending order by first sorting ascending then reversing.
    
    Args:
        lst: A list of numbers
    
    Returns:
        New list sorted in descending order
    """
    return sorted(lst)[::-1]

# Example usage
if __name__ == "__main__":
    sample_list = [5, 2, 8, 1, 9, 3]
    result = sort_descending(sample_list)
    print(f"Original list: {sample_list}")
    print(f"Sorted in descending order: {result}")
    
    # Additional test cases
    print(f"\nSorting [10, 5, 8, 2, 1] in descending: {sort_descending([10, 5, 8, 2, 1])}")
    print(f"Sorting [] in descending: {sort_descending([])}")
    print(f"Sorting [42] in descending: {sort_descending([42])}")
    print(f"Sorting [-3, -1, -7, 0, 5] in descending: {sort_descending([-3, -1, -7, 0, 5])}")