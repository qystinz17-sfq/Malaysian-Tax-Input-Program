import csv
import os
import pandas as pd


# 1. Calculate Chargeable Income
def calculate_chargeable_income(annual_income, total_tax_relief):

    chargeable_income = annual_income - total_tax_relief

    if chargeable_income < 0:
        chargeable_income = 0

    return chargeable_income


# 2. Calculate Tax Before Rebate
def calculate_tax_before_rebate(chargeable_income):

    tax = 0

    if chargeable_income > 2000000:
        tax += (chargeable_income - 2000000) * 0.30
        chargeable_income = 2000000

    if chargeable_income > 600000:
        tax += (chargeable_income - 600000) * 0.28
        chargeable_income = 600000

    if chargeable_income > 400000:
        tax += (chargeable_income - 400000) * 0.26
        chargeable_income = 400000

    if chargeable_income > 100000:
        tax += (chargeable_income - 100000) * 0.25
        chargeable_income = 100000

    if chargeable_income > 70000:
        tax += (chargeable_income - 70000) * 0.19
        chargeable_income = 70000

    if chargeable_income > 50000:
        tax += (chargeable_income - 50000) * 0.11
        chargeable_income = 50000

    if chargeable_income > 35000:
        tax += (chargeable_income - 35000) * 0.06
        chargeable_income = 35000

    if chargeable_income > 20000:
        tax += (chargeable_income - 20000) * 0.03
        chargeable_income = 20000

    if chargeable_income > 5000:
        tax += (chargeable_income - 5000) * 0.01

    return round(tax, 2)


# 3. Calculate Tax Rebate
def calculate_tax_rebate(chargeable_income, tax_before_rebate):

    if chargeable_income <= 35000:
        return min(400, tax_before_rebate)

    return 0


# 4. Calculate Final Tax
def calculate_final_tax(tax_before_rebate, tax_rebate):

    final_tax = tax_before_rebate - tax_rebate

    if final_tax < 0:
        final_tax = 0

    return round(final_tax, 2)


# 5. Register User
def register_user():

    print("\n===== USER REGISTRATION =====")

    user_id = input("Enter User ID: ").strip()
    ic_number = input("Enter 12-digit IC Number: ").strip()

    if user_id == "":
        print("User ID cannot be empty.")
        return

    if len(ic_number) != 12 or not ic_number.isdigit():
        print("Invalid IC Number. Please enter exactly 12 digits.")
        return

    # Check whether the User ID already exists
    if os.path.exists("users.csv") and os.path.getsize("users.csv") > 0:

        with open("users.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            if reader.fieldnames != ["User ID", "IC Number"]:
                print("Incorrect users.csv format.")
                print("Please check the CSV header.")
                return

            for row in reader:

                if row["User ID"] == user_id:
                    print("User ID already exists.")
                    return

    # Save user information
    file_exists = os.path.exists("users.csv")

    with open("users.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize("users.csv") == 0:
            writer.writerow(["User ID", "IC Number"])

        writer.writerow([user_id, ic_number])

    print("Registration successful!")
    print("Your password is the last 4 digits of your IC Number.")


# 6. Login User
def login_user():

    print("\n===== USER LOGIN =====")

    user_id = input("Enter User ID: ").strip()
    password = input("Enter Password (last 4 digits of IC): ").strip()

    if not os.path.exists("users.csv") or os.path.getsize("users.csv") == 0:
        print("No registered users found.")
        return None

    with open("users.csv", "r", newline="") as file:

        reader = csv.DictReader(file)

        if reader.fieldnames != ["User ID", "IC Number"]:
            print("Incorrect users.csv format.")
            return None

        for row in reader:

            if row["User ID"] == user_id:

                if row["IC Number"][-4:] == password:
                    print("Login successful!")
                    return user_id
                print("Invalid User ID or password.")
    return None

# 7. Save Tax Record
def save_tax_record(user_id, annual_income, total_tax_relief,
                    chargeable_income, tax_before_rebate,
                    tax_rebate, final_tax, test_case_id):

    new_record = {
        "User ID": user_id,
        "Test Case ID": test_case_id,
        "Year of Assessment": 2026,
        "Annual Income": annual_income,
        "Total Tax Relief": total_tax_relief,
        "Chargeable Income": chargeable_income,
        "Tax Before Rebate": tax_before_rebate,
        "Tax Rebate": tax_rebate,
        "Final Tax Payable": final_tax
    }

    records = []

    # Read previous records
    if os.path.exists("tax_records.csv") and os.path.getsize("tax_records.csv") > 0:

        old_data = pd.read_csv(
            "tax_records.csv",
            dtype={"User ID": str}
        )

        records = old_data.to_dict(orient="records")

    # Add new record into the list
    records.append(new_record)

    # Convert list of dictionaries into DataFrame
    df = pd.DataFrame(records)

    # Save DataFrame into CSV file
    df.to_csv("tax_records.csv", index=False)

    print("Tax record saved successfully!")


# 8. View Previous Tax Records
def view_tax_records(user_id):

    print("\n===== PREVIOUS TAX RECORDS =====")

    if not os.path.exists("tax_records.csv") or os.path.getsize("tax_records.csv") == 0:
        print("No tax records found.")
        return

    records = pd.read_csv(
        "tax_records.csv",
        dtype={"User ID": str}
    )

    if "User ID" not in records.columns:
        print("Incorrect tax_records.csv format.")
        return

    user_records = records[records["User ID"] == user_id]

    if user_records.empty:
        print("No tax records found.")
    else:
        print(user_records.to_string(index=False))