# Activity 1: Create and use a dictionary

def main():
    customer = {
        "CompanyName": "ABC Corp",
        "ContactName": "John Smith",
        "Phone": "123-456-7890"
    }

    print("Customer Info:")
    print("Company:", customer["CompanyName"])
    print("Contact:", customer["ContactName"])
    print("Phone:", customer["Phone"])

if __name__ == "__main__":
    main()
