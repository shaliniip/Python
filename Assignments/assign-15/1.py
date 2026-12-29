def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    get_squares = lambda data: list(map(lambda x: x ** 2, data))
    print(get_squares(nums))

if __name__ == "__main__":
    main()