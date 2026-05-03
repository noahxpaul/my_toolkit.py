# Build a toolkit of reusable functions for common calculations.

def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Find the maximum and minimum values in a list of numbers without using the built-in max() and min() functions.
def find_max_and_min(numbers):
    if not numbers:
        return None, None
    
    max_val = numbers[0]
    min_val = numbers[0]
    for num in numbers[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    return max_val, min_val

# Takes a list of items and a target item, and returns the number of times the target appears in the list, without using the built-in count() method.
def count_occurrences(items, target):
    return sum(1 for item in items if item == target)

# Takes a string and returns True if it reads the same forwards and backwards, False otherwise. Case insensitive, ignores spaces. 
def is_palindrome(text):
    text = ''.join(c.lower() for c in text if c.isalnum())
    return text == text[::-1]

# Create a report with the given title and scores. Uses calculate_average, find_max_and_min. Returns a formatted string report. 
def create_report(title, scores):
    avg = calculate_average(scores)
    max_score, min_score = find_max_and_min(scores)
    return {
        "title": title,
        "average": avg,
        "max": max_score,
        "min": min_score
    }

#Test the functions
if __name__ == "__main__":
    test_scores = [85, 92, 78, 95, 88, 70, 93]

print(f"Average: {calculate_average(test_scores)}")
print(f"Max/Min: {find_max_and_min(test_scores)}")
print(f"Count of 85: {count_occurrences(test_scores, 85)}")
print(f"'racecar' palindrome: {is_palindrome('racecar')}")
print(f"'hello' palindrome: {is_palindrome('hello')}")
print()
print(create_report("Class Scores", test_scores))