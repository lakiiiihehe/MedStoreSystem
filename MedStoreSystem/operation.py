import datetime

# Validate number 
def get_number(message):
    '''
    This function checks valid integer input
    '''
    while True:
        try:
            num = int(input(message))
            if num < 0:
                print("Please enter a positive number")
            else:
                return num
        except:
            print("Please enter a valid number")



# display the medicines in table 
def display_medicines(medicines):
    '''
    This function displays medicines in table format
    '''

    print("\nAvailable Medicines:\n")

    print(f"{'Name':<22}{'Brand':<18}{'Stock':<8}{'Tablet':<8}{'Strip':<8}{'Per Strip':<10}")
    print("-" * 75)

    for name, details in medicines.items():
        print(f"{name:<22}{details['brand']:<18}{details['stock']:<8}{details['tablet_rate']:<8}{details['strip_rate']:<8}{details['per_strip']:<10}")


#SELL
def sell_medicine(medicines):
    '''
    This function handles selling medicines
    '''
    customer = input("\nEnter customer name: ")
    n = get_number("How many medicines: ")

    bill = []
    grand_total = 0
    total_discount = 0

    for i in range(n):
        name = input("\nEnter medicine name: ")

        #checking availability of medicine

        if name not in medicines:
            print("Medicine not found")
            continue

        unit = input("Unit (tablet/strip): ")
        qty = get_number("Quantity: ")

        med = medicines[name]

        #unit checking and price calculation

        if unit == "tablet":
            required = qty
            price = qty * med["tablet_rate"]

        elif unit == "strip":
            required = qty * med["per_strip"]
            price = qty * med["strip_rate"]

        else:
            print("Invalid unit")
            continue

        if required > med["stock"]:
            print("Not enough stock")
            continue

        discount = 0

        if unit == "strip" and qty >= 2:
            discount = price * 0.05

        total = price - discount

        med["stock"] = med["stock"] - required

        bill.append([name, med["brand"], unit, qty, price, discount, total])

        grand_total += total
        total_discount += discount

    # cheacking if any sales is done 
    if len(bill) > 0:
        generate_sales_invoice(customer, bill, grand_total, total_discount)
    else:
        print("\nNo valid medicines sold. Invoice not generated.")



#SALES INVOICE
def generate_sales_invoice(customer, bill, grand_total, total_discount):
    '''
    Generates a Sales Invoice  
    '''

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "sales_" + date.replace(":", "-") + ".txt"

    file = open(filename, "w")

    print("\n" + "=" * 65)
    print("                    SALES INVOICE")
    print("=" * 65)
    print("Customer :", customer)
    print("Date     :", date)
    print("-" * 65)

    header = f"{'Medicine':<20}{'Brand':<15}{'Unit':<10}{'Qty':<6}{'Total':<10}"

    file.write("SALES INVOICE\n")
    file.write("Customer: " + customer + "\n")
    file.write("Date: " + date + "\n\n")
    file.write(header + "\n")
    file.write("-" * 65 + "\n")

    print(header)
    print("-" * 65)

    for item in bill:
        line = f"{item[0]:<20}{item[1]:<15}{item[2]:<10}{item[3]:<6}{item[6]:<10}"
        file.write(line + "\n")
        print(line)

    print("-" * 65)
    print(f"Total Discount : {total_discount}")
    print(f"Grand Total    : {grand_total}")
    print("=" * 65)

    file.write("-" * 65 + "\n")
    file.write(f"Total Discount: {total_discount}\n")
    file.write(f"Grand Total: {grand_total}\n")
    file.write("=" * 65 + "\n")

    file.close()

    print("\nInvoice generated:", filename)


#Restock
def restock_medicine(medicines):
    '''
    This function handles restocking medicines
    '''
    supplier = input("\nEnter supplier name: ")
    n = get_number("How many medicines to restock: ")

    bill = []
    total_cost = 0

    for i in range(n):
        name = input("\nEnter medicine name: ")

        #checking aviability of medicine

        if name not in medicines:
            print("Medicine not found")
            continue

        unit = input("Unit (tablet/strip): ")
        qty = get_number("Quantity: ")

        med = medicines[name]

        #unit checcking and cost calculating
        if unit == "tablet":
            added = qty
            cost = qty * med["tablet_rate"]

        elif unit == "strip":
            added = qty * med["per_strip"]
            cost = qty * med["strip_rate"]

        else:
            print("Invalid unit")
            continue

        med["stock"] += added

        bill.append([name, med["brand"], unit, qty, cost])
        total_cost += cost

    # cheacking if any restock is done 

    if len(bill) > 0:
        generate_restock_invoice(supplier, bill, total_cost)
    else:
        print("\nNo valid medicines restocked. Invoice not generated.")


#restock invoice
def generate_restock_invoice(supplier, bill, total_cost):
    '''
    Generates a Restock Invoiceo
    '''

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "restock_" + date.replace(":", "-") + ".txt"

    file = open(filename, "w")

    print("\n" + "=" * 65)
    print("                  RESTOCK INVOICE")
    print("=" * 65)
    print("Supplier :", supplier)
    print("Date     :", date)
    print("-" * 65)

    header = f"{'Medicine':<20}{'Brand':<15}{'Unit':<10}{'Qty':<6}{'Cost':<10}"

    file.write("RESTOCK INVOICE\n")
    file.write("Supplier: " + supplier + "\n")
    file.write("Date: " + date + "\n\n")
    file.write(header + "\n")
    file.write("-" * 65 + "\n")

    print(header)
    print("-" * 65)

    for item in bill:
        line = f"{item[0]:<20}{item[1]:<15}{item[2]:<10}{item[3]:<6}{item[4]:<10}"
        file.write(line + "\n")
        print(line)

    print("-" * 65)
    print(f"Total Cost : {total_cost}")
    print("=" * 65)

    file.write("-" * 65 + "\n")
    file.write(f"Total Cost: {total_cost}\n")
    file.write("=" * 65 + "\n")

    file.close()

    print("\nRestock invoice generated:", filename)
