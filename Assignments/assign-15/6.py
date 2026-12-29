from functools import reduce

def main():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    if not nums:
        print("List is empty.")
        return
    min_element = lambda data: reduce(lambda a, b: a if a < b else b, data)
    print(min_element(nums))

if __name__ == "__main__":
    main()