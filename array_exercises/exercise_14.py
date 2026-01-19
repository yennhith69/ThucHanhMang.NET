"""
Exercise 14: Given two lists A and B, return their union (all unique elements from both lists).
"""

def list_union(list_a, list_b):
    """
    Return the union of two lists (all unique elements from both lists).
    
    Args:
        list_a: First list
        list_b: Second list
    
    Returns:
        List containing all unique elements from both lists
    """
    # Convert both lists to sets and find union
    set_a = set(list_a)
    set_b = set(list_b)
    union = set_a.union(set_b)
    
    # Convert back to list
    return list(union)

# Alternative implementation preserving order (elements from first list first, then unique elements from second list)
def list_union_preserve_order(list_a, list_b):
    """
    Return the union of two lists preserving order (from first list then second).
    
    Args:
        list_a: First list
        list_b: Second list
    
    Returns:
        List containing all unique elements from both lists (preserving order)
    """
    result = []
    
    # Add unique elements from first list
    for item in list_a:
        if item not in result:
            result.append(item)
    
    # Add unique elements from second list that aren't in the result yet
    for item in list_b:
        if item not in result:
            result.append(item)
    
    return result

# Example usage
if __name__ == "__main__":
    list_a = [1, 2, 3, 4, 5]
    list_b = [4, 5, 6, 7, 8]
    result = list_union(list_a, list_b)
    print(f"List A: {list_a}")
    print(f"List B: {list_b}")
    print(f"Union: {result}")
    
    # Additional test cases
    print(f"\nUnion of [1, 2, 3, 2, 1] and [2, 3, 4, 3]: {list_union([1, 2, 3, 2, 1], [2, 3, 4, 3])}")
    print(f"Union of [] and [1, 2, 3]: {list_union([], [1, 2, 3])}")
    print(f"Union of [1, 2, 3] and []: {list_union([1, 2, 3], [])}")
    print(f"Union of ['a', 'b', 'c'] and ['c', 'd', 'e']: {list_union(['a', 'b', 'c'], ['c', 'd', 'e'])}")