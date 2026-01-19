"""
Exercise 13: Given two lists A and B, return their intersection (elements present in both lists).
"""

def list_intersection(list_a, list_b):
    """
    Return the intersection of two lists (elements present in both lists).
    
    Args:
        list_a: First list
        list_b: Second list
    
    Returns:
        List containing elements present in both lists (without duplicates)
    """
    # Convert both lists to sets and find intersection
    set_a = set(list_a)
    set_b = set(list_b)
    intersection = set_a.intersection(set_b)
    
    # Convert back to list
    return list(intersection)

# Alternative implementation preserving order from the first list
def list_intersection_preserve_order(list_a, list_b):
    """
    Return the intersection of two lists preserving order from the first list.
    
    Args:
        list_a: First list
        list_b: Second list
    
    Returns:
        List containing elements present in both lists (preserving order from first list)
    """
    set_b = set(list_b)  # Convert to set for O(1) lookup
    intersection = []
    
    for item in list_a:
        if item in set_b and item not in intersection:
            intersection.append(item)
    
    return intersection

# Example usage
if __name__ == "__main__":
    list_a = [1, 2, 3, 4, 5]
    list_b = [4, 5, 6, 7, 8]
    result = list_intersection(list_a, list_b)
    print(f"List A: {list_a}")
    print(f"List B: {list_b}")
    print(f"Intersection: {result}")
    
    # Additional test cases
    print(f"\nIntersection of [1, 2, 3, 2, 1] and [2, 3, 4, 3]: {list_intersection([1, 2, 3, 2, 1], [2, 3, 4, 3])}")
    print(f"Intersection of [] and [1, 2, 3]: {list_intersection([], [1, 2, 3])}")
    print(f"Intersection of [1, 2, 3] and []: {list_intersection([1, 2, 3], [])}")
    print(f"Intersection of ['a', 'b', 'c'] and ['c', 'd', 'e']: {list_intersection(['a', 'b', 'c'], ['c', 'd', 'e'])}")