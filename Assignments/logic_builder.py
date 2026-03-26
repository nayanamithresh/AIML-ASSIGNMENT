# Function to clean data (remove missing values)
def clean_data(data):
    cleaned = []
    for i in data:
        if i is not None:   # handling missing values
            cleaned.append(i)
    return cleaned

# FizzBuzz function
def fizz_buzz(data):
    fizz = 0
    buzz = 0
    fizzbuzz = 0

    for i in data:
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            fizzbuzz += 1
        elif i % 3 == 0:
            print("Fizz")
            fizz += 1
        elif i % 5 == 0:
            print("Buzz")
            buzz += 1
        else:
            print(i)

    # Counts
    print("\nCounts:")
    print("Fizz:", fizz)
    print("Buzz:", buzz)
    print("FizzBuzz:", fizzbuzz)

# Creating data with missing values
numbers = list(range(1, 51))
numbers[10] = None   # example missing value
numbers[20] = None

# Cleaning data
cleaned_numbers = clean_data(numbers)

# Applying FizzBuzz
fizz_buzz(cleaned_numbers)