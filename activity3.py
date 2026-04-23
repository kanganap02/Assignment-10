# Activity 3: List of dictionaries

def main():
    customers = [
        {"CompanyName": "ABC Corp", "ContactName": "John Smith", "Phone": "111-111-1111"},
        {"CompanyName": "XYZ Inc", "ContactName": "Alice Brown", "Phone": "222-222-2222"},
        {"CompanyName": "Tech Ltd", "ContactName": "Bob White", "Phone": "333-333-3333"}
    ]

    print("All Customers:\n")

    for customer in customers:
        print(customer["CompanyName"], "-", customer["ContactName"], "-", customer["Phone"])

if __name__ == "__main__":
    main()
