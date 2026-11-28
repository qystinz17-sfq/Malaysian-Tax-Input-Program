from Functions import (
    calculate_chargeable_income,
    calculate_tax_before_rebate,
    calculate_tax_rebate,
    calculate_final_tax,
    register_user,
    login_user,
    save_tax_record,
    view_tax_records
)


# 1. Tax Calculation
def tax_calculation(user_id):

    print("\n===== TAX CALCULATION =====")

    try:

        test_case_id = input(
            "Enter Test Case ID (T01-T05 or Individual): "
        ).strip()

        annual_income = float(
            input("Enter Annual Income (RM): ")
        )

        total_tax_relief = float(
            input("Enter Total Tax Relief (RM): ")
        )

        # Validate annual income
        if annual_income < 0:
            print("Annual income cannot be negative.")
            return

        # Validate tax relief
        if total_tax_relief < 0 or total_tax_relief > annual_income:
            print("Invalid tax relief amount.")
            return

        # Calculate chargeable income
        chargeable_income = calculate_chargeable_income(
            annual_income,
            total_tax_relief
        )

        # Calculate tax before rebate
        tax_before_rebate = calculate_tax_before_rebate(
            chargeable_income
        )

        # Calculate tax rebate
        tax_rebate = calculate_tax_rebate(
            chargeable_income,
            tax_before_rebate
        )

        # Calculate final tax payable
        final_tax = calculate_final_tax(
            tax_before_rebate,
            tax_rebate
        )

        # Display tax calculation result
        print("\n========== MALAYSIAN TAX CALCULATION ==========")

        print("Year of Assessment: 2026")
        print(f"Annual Income: RM {annual_income:.2f}")
        print(f"Total Tax Relief: RM {total_tax_relief:.2f}")
        print(f"Chargeable Income: RM {chargeable_income:.2f}")
        print(f"Tax Before Rebate: RM {tax_before_rebate:.2f}")
        print(f"Tax Rebate: RM {tax_rebate:.2f}")
        print(f"Final Tax Payable: RM {final_tax:.2f}")

        print("===============================================")

        # Save tax record
        save_tax_record(
            user_id,
            annual_income,
            total_tax_relief,
            chargeable_income,
            tax_before_rebate,
            tax_rebate,
            final_tax,
            test_case_id
        )

    except ValueError:

        print("Invalid input. Please enter numbers only.")


# 2. User Menu
def user_menu(user_id):

    while True:

        print("\n===== USER MENU =====")
        print("1. Calculate Tax")
        print("2. View Previous Tax Records")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":

            tax_calculation(user_id)

        elif choice == "2":

            view_tax_records(user_id)

        elif choice == "3":

            print("You have logged out.")
            break

        else:

            print("Invalid choice. Please try again.")


# 3. Main Program
def main():

    while True:

        print("\n===== MALAYSIAN TAX INPUT PROGRAM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            register_user()

        elif choice == "2":

            logged_in_user = login_user()

            if logged_in_user is not None:

                print(f"Welcome, {logged_in_user}!")

                user_menu(logged_in_user)

        elif choice == "3":

            print("Thank you for using the program.")
            break

        else:

            print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()