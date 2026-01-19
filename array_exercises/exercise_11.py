"""
Exercise 11: Given a list of numbers, sort the elements in ascending order.
"""

def sort_ascending(lst):
    """
    Sort a list of numbers in ascending order.
    
    Args:
        lst: A list of numbers
    
    Returns:
        New list sorted in ascending order
    """
    return sorted(lst)

# Alternative implementation using the sort method (returns the same list object after sorting)
def sort_ascending_inplace(lst):
    """
    Sort a list of numbers in ascending order (in-place modification).
    
    Args:
        lst: A list of numbers (will be modified)
    
    Returns:
        The same list object sorted in ascending order
    """
    lst_copy = lst.copy()  # Make a copy to avoid modifying the original
    lst_copy.sort()
    return lst_copy

# Example usage
if __name__ == "__main__":
    sample_list = [5, 2, 8, 1, 9, 3]
    result = sort_ascending(sample_list)
    print(f"Original list: {sample_list}")
    print(f"Sorted in ascending order: {result}")
    
    # Additional test cases
    print(f"\nSorting [10, 5, 8, 2, 1]: {sort_ascending([10, 5, 8, 2, 1])}")
    print(f"Sorting []: {sort_ascending([])}")
    print(f"Sorting [42]: {sort_ascending([42])}")
    print(f"Sorting [-3, -1, -7, 0, 5]: {sort_ascending([-3, -1, -7, 0, 5])}")