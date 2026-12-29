

def main():
    while True:
        au = input("AU: ")
        try:
            au = float(au)
            break
        except ValueError:
            continue
    
    print(f"{au} AU is {convert(au)} m!")

def convert(au):
    if not isinstance(au, (int, float)): # isinstance(object, (type,type) ) check if an object is an instance of specific type
        raise TypeError("au must be an int or float") #raise our own typeerror to have specific error message
    return au * 149597870700

if __name__ == "__main__":
    main()