def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    count_evens = lambda data: len(list(filter(lambda x: x % 2 == 0, data)))
    print(count_evens(nums))

if __name__ == "__main__":
    main()