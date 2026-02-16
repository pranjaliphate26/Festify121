def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def kelvin_to_celsius(k):
    return k - 273.15

def main():
    while True:
        print("\nTemperature Conversion Menu:")
        print("1. Celsius to Fahrenheit & Kelvin")
        print("2. Fahrenheit to Celsius & Kelvin")
        print("3. Kelvin to Celsius & Fahrenheit")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            c = float(input("Enter temperature in Celsius: "))
            print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")
            print(f"{c}°C = {celsius_to_kelvin(c):.2f}K")

        elif choice == "2":
            f = float(input("Enter temperature in Fahrenheit: "))
            c = fahrenheit_to_celsius(f)
            print(f"{f}°F = {c:.2f}°C")
            print(f"{f}°F = {celsius_to_kelvin(c):.2f}K")

        elif choice == "3":
            k = float(input("Enter temperature in Kelvin: "))
            c = kelvin_to_celsius(k)
            print(f"{k}K = {c:.2f}°C")
            print(f"{k}K = {celsius_to_fahrenheit(c):.2f}°F")

        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again!")

if __name__ == "__main__":
    main()