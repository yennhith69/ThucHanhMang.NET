"""
Exercise 2: Given a list of numbers, compute the average, maximum value, and minimum value.
"""

def compute_stats(numbers):
    """
    Compute average, maximum, and minimum values of a list.
    
    Args:
        numbers: A list of numbers
    
    Returns:
        A tuple containing (average, maximum, minimum)
    """
    if not numbers:
        return None, None, None
    
    avg = sum(numbers) / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    
    return avg, maximum, minimum

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]
    avg, max_val, min_val = compute_stats(sample_list)
    print(f"List: {sample_list}")
    print(f"Average: {avg}, Maximum: {max_val}, Minimum: {min_val}")
    
    # Additional test cases
    avg2, max2, min2 = compute_stats([10, 20, 30])
    print(f"\nList: [10, 20, 30]")
    print(f"Average: {avg2}, Maximum: {max2}, Minimum: {min2}")
    
    avg3, max3, min3 = compute_stats([])
    print(f"\nList: []")
    print(f"Average: {avg3}, Maximum: {max3}, Minimum: {min3}")
    
    avg4, max4, min4 = compute_stats([-1, -5, -2, -10])
    print(f"\nList: [-1, -5, -2, -10]")
    print(f"Average: {avg4}, Maximum: {max4}, Minimum: {min4}")