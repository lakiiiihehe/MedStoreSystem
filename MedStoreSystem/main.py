from read import load_inventory 
from write import save_inventory 
from operation import display_medicines, sell_medicine, restock_medicine

medicines = load_inventory()

while True:
    # automatic display
    display_medicines(medicines)

    print("\n1. Sell Medicine")
    print("2. Restock Medicine")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        sell_medicine(medicines)
        save_inventory(medicines)

    elif choice == "2":
        restock_medicine(medicines)
        save_inventory(medicines)

    elif choice == "3":
        print("Program ended")
        break

    else:
        print("Invalid choice")
