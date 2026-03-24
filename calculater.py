def main():
    print("--- Welcome to the Tip Calculator ---")
    
    try:
        # Get the total bill amount
        bill = float(input("What was the total bill? $"))
        
        # Get the tip percentage
        tip_percent = float(input("How much tip would you like to give? (e.g., 10, 12, or 15): "))
        
        # Get the number of people to split the bill
        people = int(input("How many people to split the bill? "))

        # Calculations
        tip_amount = bill * (tip_percent / 100)
        total_with_tip = bill + tip_amount
        bill_per_person = total_with_tip / people

        # Formatting to 2 decimal places
        final_amount = "{:.2f}".format(bill_per_person)

        print(f"\n--- Results ---")
        print(f"Total tip: ${tip_amount:.2f}")
        print(f"Total bill including tip: ${total_with_tip:.2f}")
        print(f"Each person should pay: ${final_amount}")

    except ValueError:
        print("Invalid input! Please enter numbers only (e.g., 25.50 or 15).")

if __name__ == "__main__":
    main()