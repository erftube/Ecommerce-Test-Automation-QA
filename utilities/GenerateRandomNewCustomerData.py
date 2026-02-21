import random
import string
import os
import csv
from datetime import datetime, timedelta
import pandas as pd


def generate_random_user():
    """
    Generate a random customer with realistic data.

    Returns:
        dict: Randomized customer details including name, email, password, gender, birth date,
              company, comment, tax status, manager vendor, account status, newsletter, and roles.
    """
    first_names = ["Rupa", "Pawan", "Priyanka", "Arun"]
    last_names = ["Singh", "Yadav", "Sharma", "Pandey"]

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    # Generate email with random number
    random_number = str(random.randint(100, 999))
    email = f"{first_name.lower()}_{last_name.lower()}{random_number}@gmail.com"

    # Generate random password
    password_characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(password_characters) for _ in range(8))

    # Determine gender
    gender = "Female" if first_name in ['Rupa', 'Priyanka'] else "Male"

    # Generate random birth date between 18 and 60 years old
    today = datetime.now()
    birth_date = today - timedelta(days=random.randint(18 * 365, 60 * 365))
    formatted_birth_date = birth_date.strftime('%m-%d-%Y')

    comment = f"Random comment for user {first_name} {last_name}"

    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "password": password,
        "gender": gender,
        "birth_date": formatted_birth_date,
        "company_name": random.choice(['TCS', 'Walmart', 'Wipro', 'HCL']),
        "comment": comment,
        "tax_exempt": random.choice([True, False]),
        "manager_vendor": random.choice(['1', '2']),
        "account_status": random.choice([True, False]),
        "newsletter": [random.choice(["Your store name", "Test store 2"])],
        "customer_role": random.choice([
            ['Registered'],
            ['Guests'],
            ['Registered', 'Administrators'],
            ['Registered', 'Forum Moderators'],
            ['Registered', 'Vendors'],
            ['Registered', 'Administrators', 'Forum Moderators'],
            ['Registered', 'Administrators', 'Forum Moderators', 'Vendors']
        ])
    }


def saveNewCustomerData2CSV(data, filename):
    """
    Save customer data to a CSV file. Creates the file with headers if it does not exist.

    Args:
        data (dict): Customer data to save.
        filename (str): Path to CSV file.
    """
    file_exists = os.path.isfile(filename)
    with open(filename, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=data.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)


def getDataForSearch():
    """
    Retrieve the most recently created customer from CSV data for searching.

    Returns:
        dict: Customer data of the most recently created customer with 'Customer_Created' marked as 'Created'.
    """
    df = pd.read_csv(".//TestData/NewCustomerData.csv")
    recent_customers = df[df['Customer_Created'] == 'Created'].sort_index(ascending=False).head(2)
    record_dict = recent_customers.to_dict(orient='records')
    return record_dict[0]



if __name__ == "__main__":
    for i in range(25):
        customer = generate_random_user()
        print(customer)
        saveNewCustomerData2CSV(customer, '../TestData/NewCustomerData.csv')