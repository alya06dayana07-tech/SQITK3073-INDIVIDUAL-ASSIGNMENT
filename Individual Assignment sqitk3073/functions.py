import pandas as pd

def calculate_chargeable_income(annual_income, total_tax_relief):
    chargeable_income = annual_income - total_tax_relief

    if chargeable_income < 0:
        chargeable_income = 0

    return chargeable_income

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

    return tax

def calculate_tax_rebate(chargeable_income, tax_before_rebate):
    if chargeable_income <= 35000:
        return min(400, tax_before_rebate)
    return 0


def calculate_final_tax(tax_before_rebate, tax_rebate):
    final_tax = tax_before_rebate - tax_rebate

    if final_tax < 0:
        final_tax = 0

    return final_tax

import csv
import os

def register_user():
    print("\n===== REGISTER =====")

    user_id = input("Enter User ID: ")
    password = input("Enter Password: ")

    if os.path.exists("users.csv"):
        with open("users.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            users = list(reader)
    else:
        users = []

    for user in users:
        if user["User ID"] == user_id:
            print("User ID already exists.")
            return

    with open("users.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not os.path.exists("users.csv") or os.path.getsize("users.csv") == 0:
            writer.writerow(["User ID", "Password"])

        writer.writerow([user_id, password])

    print("Registration successful!")


def login_user():
    print("\n===== LOGIN =====")

    user_id = input("Enter User ID: ")
    password = input("Enter Password: ")

    if not os.path.exists("users.csv"):
        print("No registered users found.")
        return None

    with open("users.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for user in reader:
            if user["User ID"] == user_id and user["Password"] == password:
                print("Login successful!")
                return user_id

    print("Invalid User ID or password.")
    return None


def save_tax_record(user_id, annual_income, total_tax_relief,
                    chargeable_income, tax_before_rebate,
                    tax_rebate, final_tax, test_case_id):

    tax_record = {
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

    new_records = pd.DataFrame([tax_record])

    try:
        old_records = pd.read_csv("tax_records.csv")
        all_records = pd.concat(
            [old_records, new_records],
            ignore_index=True
        )

    except (FileNotFoundError, pd.errors.EmptyDataError):
        all_records = new_records

    all_records.to_csv("tax_records.csv", index=False)

    print("Tax record saved successfully!")


def view_tax_records(user_id):

    try:
        records = pd.read_csv("tax_records.csv")

    except (FileNotFoundError, pd.errors.EmptyDataError):
        print("No tax records found.")
        return

    user_records = records[
        records["User ID"].astype(str) == str(user_id)
    ]

    if user_records.empty:
        print("You have no previous tax records.")
        return

    print("\n===== YOUR PREVIOUS TAX RECORDS =====")

    for _, record in user_records.iterrows():

        print("\nYear of Assessment:",
              record["Year of Assessment"])

        print("Annual Income: RM",
              f'{record["Annual Income"]:.2f}')

        print("Total Tax Relief: RM",
              f'{record["Total Tax Relief"]:.2f}')

        print("Chargeable Income: RM",
              f'{record["Chargeable Income"]:.2f}')

        print("Tax Before Rebate: RM",
              f'{record["Tax Before Rebate"]:.2f}')

        print("Tax Rebate: RM",
              f'{record["Tax Rebate"]:.2f}')

        print("Final Tax Payable: RM",
              f'{record["Final Tax Payable"]:.2f}')

        print("------------------------------------")


