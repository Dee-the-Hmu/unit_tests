
def main():
    x = int(input("x: "))
    print("x squared is, ", square(x))


def square(x):
    return x * x

def average(numbers):
    if not numbers:
        raise ValueError("numbers cannot be empty")

    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    main()