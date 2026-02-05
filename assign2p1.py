def calculate_current():
    try:

        v = float(input("Enter the voltage (V) in Volts: "))
        r = float(input("Enter the resistance (R) in Ohms: "))

        if r == 0:
            print("Error: Resistance cannot be zero.")
            return

        current = v / r
        print(f"\nThe calculated current is: {current:.2f} A")

        if current < 0.5:
            print("Nature: Low current")
        elif 0.5 <= current <= 2:
            print("Nature: Normal current")
        else:
            print("Nature: High current")

    except ValueError:
        print("Invalid input! Please enter numerical values.")

if __name__ == "__main__":
    calculate_current()