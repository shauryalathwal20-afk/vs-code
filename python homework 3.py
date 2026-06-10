from typing import List


def sum_numbers(numbers: List[float]) -> float:
    return sum(numbers)


def average(numbers: List[float]) -> float:
    return sum(numbers) / len(numbers) if numbers else 0.0


def get_non_negative_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Invalid integer. Try again.")


def get_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Try again.")


def main() -> None:
    count = get_non_negative_int("How many numbers do you want to input? ")
    if count == 0:
        print("No numbers to sum.")
        return

    numbers: List[float] = []
    for i in range(count):
        number = get_float(f"Enter number {i + 1}: ")
        numbers.append(number)

    total_sum = sum_numbers(numbers)
    avg = average(numbers)
    print(f"The sum of all the numbers is: {total_sum}")
    print(f"The average of the numbers is: {avg}")


if __name__ == "__main__":
    main()