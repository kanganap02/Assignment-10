import csv

# Load customers from CSV
def load_customers(filename):
    customers = []
    try:
        with open(filename, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                customers.append(row)
    except FileNotFoundError:
        print("File not found.")
    return customers


# Display selected fields
def display(customers, fields):
    if not customers:
        print("No results found.")
        return
    for c in customers:
        for f in fields:
            print(f"{f}: {c[f]}")
        print("-" * 30)


# Sort function
def sort_data(customers, key):
    return sorted(customers, key=lambda x: x[key].lower())


# Search function
def search_data(customers, key, term):
    term = term.lower()
    return [c for c in customers if term in c[key].lower()]


# Main menu
def main():
    filename = "a10_customers.csv"
    customers = load_customers(filename)

    if not customers:
        return

    while True:
        print("\n1. Sort by Company Name")
        print("2. Sort by Contact Name")
        print("3. Search Company")
        print("4. Search Contact")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            data = sort_data(customers, "CompanyName")
            display(data, ["CompanyName", "ContactName", "Phone"])

        elif choice == "2":
            data = sort_data(customers, "ContactName")
            display(data, ["ContactName", "CompanyName", "Phone"])

        elif choice == "3":
            term = input("Enter company name: ")
            data = search_data(customers, "CompanyName", term)
            display(data, ["CompanyName", "ContactName", "Phone"])

        elif choice == "4":
            term = input("Enter contact name: ")
            data = search_data(customers, "ContactName", term)
            display(data, ["ContactName", "CompanyName", "Phone"])

        elif choice == "5":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
