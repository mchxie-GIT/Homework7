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


def merge_sort(numbers):
    if len(numbers) <= 1:
        return numbers[:]

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    merged = []
    i = 0
    j = 0

    # Take the smaller front value until one half is empty.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 merge_sort.py input_file")
        return 1

    try:
        numbers = read_numbers(sys.argv[1])
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}")
        return 1

    print("Input:")
    print(*numbers)
    result = merge_sort(numbers)
    print("Sorted:")
    print(*result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
