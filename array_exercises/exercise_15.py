"""
Exercise 15: Given a list, display how many times each value appears in the list (i.e., frequency count).
"""

def frequency_count(lst):
    """
    Count how many times each value appears in the list.
    
    Args:
        lst: A list
    
    Returns:
        Dictionary with elements as keys and their frequencies as values
    """
    freq_dict = {}
    for item in lst:
        if item in freq_dict:
            freq_dict[item] += 1
        else:
            freq_dict[item] = 1
    return freq_dict

# Alternative implementation using dictionary's get method
def frequency_count_get(lst):
    """
    Count how many times each value appears in the list using dict.get().
    
    Args:
        lst: A list
    
    Returns:
        Dictionary with elements as keys and their frequencies as values
    """
    freq_dict = {}
    for item in lst:
        freq_dict[item] = freq_dict.get(item, 0) + 1
    return freq_dict

# Alternative implementation using Counter from collections module
from collections import Counter

def frequency_count_counter(lst):
    """
    Count how many times each value appears in the list using Counter.
    
    Args:
        lst: A list
    
    Returns:
        Dictionary with elements as keys and their frequencies as values
    """
    counter = Counter(lst)
    return dict(counter)

# Example usage
if __name__ == "__main__":
    sample_list = [1, 2, 3, 2, 4, 3, 5, 1, 2]
    result = frequency_count(sample_list)
    print(f"Original list: {sample_list}")
    print(f"Frequency count: {result}")
    
    # Additional test cases
    print(f"\nFrequency count of [1, 1, 1]: {frequency_count([1, 1, 1])}")
    print(f"Frequency count of ['a', 'b', 'a', 'c', 'b', 'a']: {frequency_count(['a', 'b', 'a', 'c', 'b', 'a'])}")
    print(f"Frequency count of []: {frequency_count([])}")
    print(f"Frequency count of [1, 2, 3, 4, 5]: {frequency_count([1, 2, 3, 4, 5])}")