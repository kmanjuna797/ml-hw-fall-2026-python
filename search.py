def main():
    n = int(input("Enter the input size: "))

    numbers = []
    for i in range(n):
        num = int(input(f"Enter the number {i + 1}: "))
        numbers.append(num)

    target = int(input("Enter the number to search: "))

    result = -1
    for index, value in enumerate(numbers):
        if value == target:
            result = index
            break

    print(result)


if __name__ == "__main__":
    main()
