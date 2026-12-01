import sys


def read_numbers(filename):
    numbers = []
    with open(filename) as file:
        for line_number, line in enumerate(file, 1):
            try:
                number = int(line.strip())
            except ValueError:
                raise ValueError(f"Line {line_number} must contain one integer.")
            if number < 0:
                raise ValueError(f"Line {line_number} must be non-negative.")
            numbers.append(number)
    return numbers


def counting_sort(numbers, place):
    counts = [0] * 10
    output = [0] * len(numbers)

    for number in numbers:
        digit = (number // place) % 10
        counts[digit] += 1

    for i in range(1, 10):
        counts[i] += counts[i - 1]

    # Go right to left so equal digits keep their earlier order.
    for i in range(len(numbers) - 1, -1, -1):
        digit = (numbers[i] // place) % 10
        counts[digit] -= 1
        output[counts[digit]] = numbers[i]

    return output


def radix_sort(numbers):
    if not numbers:
        return []

    largest = max(numbers)
    place = 1
    result = numbers[:]
    while largest // place > 0:
        result = counting_sort(result, place)
        place *= 10
    return result


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 radix_sort.py input_file")
        return 1

    try:
        numbers = read_numbers(sys.argv[1])
    except (OSError, ValueError, UnicodeError) as error:
        print(f"Error: {error}")
        return 1

    print("Input:")
    print(*numbers)
    result = radix_sort(numbers)
    print("Sorted:")
    print(*result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
