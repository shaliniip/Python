from functools import reduce

def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    product_elements = lambda data: reduce(lambda a, b: a * b, data, 1) if data else 0
    print(product_elements(nums))

if __name__ == "__main__":
    main()