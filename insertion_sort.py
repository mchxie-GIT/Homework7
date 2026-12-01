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


def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        value = numbers[i]
        j = i - 1

        # Shift larger values right to make room for this value.
        while j >= 0 and numbers[j] > value:
            numbers[j + 1] = numbers[j]
            j -= 1
        numbers[j + 1] = value


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 insertion_sort.py input_file")
        return 1

    try:
        numbers = read_numbers(sys.argv[1])
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}")
        return 1

    print("Input:")
    print(*numbers)
    insertion_sort(numbers)
    print("Sorted:")
    print(*numbers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
