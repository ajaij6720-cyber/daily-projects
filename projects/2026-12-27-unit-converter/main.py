import sys

def convert():
    print("Kilometers to Miles Converter")
    try:
        km = float(input("Enter distance in kilometers: "))
        miles = km * 0.621371
        print(f"{km} kilometers is {miles:.2f} miles.")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    convert()
