def load_inventory():
    '''
   This function reads medicine data from file
    '''
    medicines = {}

    try:
        file = open("inventory.txt", "r")

        for line in file:
            data = line.replace("\n", "").split(",")

            name = data[0]

            medicines[name] = {
                "brand": data[1],
                "stock": int(data[2]),
                "tablet_rate": int(data[3]),
                "strip_rate": int(data[4]),
                "per_strip": int(data[5])
            }

        file.close()

    except:
        print("File not found!")

    return medicines



