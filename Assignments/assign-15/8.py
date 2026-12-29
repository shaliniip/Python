def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    div_by_3_and_5 = lambda data: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, data))
    print(div_by_3_and_5(nums))

if __name__ == "__main__":
    main()