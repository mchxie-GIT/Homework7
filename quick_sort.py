import sys


def read_numbers(filename):
    numbers = []
    with open(filename) as file:
        for line_number, line in enumerate(file, 1):
            try:
                number = int(line.strip())
            except ValueError:
                raise ValueError(f"Line {line_number} must contain one integer.")
            numbers.append(number)
    return numbers


def partition(numbers, low, high):
    pivot = numbers[high]
    i = low

    # Values at indices below i are less than or equal to the pivot.
    for j in range(low, high):
        if numbers[j] <= pivot:
            numbers[i], numbers[j] = numbers[j], numbers[i]
            i += 1

    numbers[i], numbers[high] = numbers[high], numbers[i]
    return i


def quick_sort(numbers, low, high):
    if low < high:
        pivot_index = partition(numbers, low, high)
        quick_sort(numbers, low, pivot_index - 1)
        quick_sort(numbers, pivot_index + 1, high)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 quick_sort.py input_file")
        return 1

    try:
        numbers = read_numbers(sys.argv[1])
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}")
        return 1

    print("Input:")
    print(*numbers)
    quick_sort(numbers, 0, len(numbers) - 1)
    print("Sorted:")
    print(*numbers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
