# Activity 2: Loop through dictionary

def main():
    customer = {
        "CompanyName": "XYZ Inc",
        "ContactName": "Alice Brown",
        "Phone": "987-654-3210"
    }

    print("Customer Details:")
    
    for key, value in customer.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
