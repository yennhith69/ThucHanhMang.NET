"""
Exercise 1: Given a list of numbers, calculate the sum of all elements in the list.
"""

def calculate_sum(numbers):
    """
    Calculate the sum of all elements in the list.
    
    Args:
        numbers: A list of numbers
    
    Returns:
        The sum of all elements in the list
    """
    return sum(numbers)

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]
    result = calculate_sum(sample_list)
    print(f"Sum of {sample_list} is: {result}")
    
    # Additional test cases
    print(f"Sum of [10, 20, 30] is: {calculate_sum([10, 20, 30])}")
    print(f"Sum of [] is: {calculate_sum([])}")
    print(f"Sum of [-1, -2, -3] is: {calculate_sum([-1, -2, -3])}")