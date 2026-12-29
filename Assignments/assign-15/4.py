from functools import reduce

def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    sum_elements = lambda data: reduce(lambda a, b: a + b, data, 0)
    print(sum_elements(nums))

if __name__ == "__main__":
    main()