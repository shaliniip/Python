def main():
    words = input("Enter strings separated by space: ").split()
    long_strings = lambda data: list(filter(lambda s: len(s) > 5, data))
    print(long_strings(words))

if __name__ == "__main__":
    main()