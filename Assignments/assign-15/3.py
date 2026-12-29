def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    get_odds = lambda data: list(filter(lambda x: x % 2 != 0, data))
    print(get_odds(nums))

if __name__ == "__main__":
    main()