def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    get_evens = lambda data: list(filter(lambda x: x % 2 == 0, data))
    print(get_evens(nums))

if __name__ == "__main__":
    main()