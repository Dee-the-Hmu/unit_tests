def main():
    name = input("What's your name?: ")
    print(hello(name))

def hello(to="world"):
    return (f"hello, {to}") #need to have a return to test

if __name__ == "__main__":
    main()
