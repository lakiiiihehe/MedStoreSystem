def save_inventory(medicines):
    '''
    This function saves updated data to file
    '''
    file = open("inventory.txt", "w")

    for name in medicines:
        d = medicines[name]

        file.write(name + "," + d["brand"] + "," + str(d["stock"]) + "," +
                   str(d["tablet_rate"]) + "," + str(d["strip_rate"]) + "," +
                   str(d["per_strip"]) + "\n")

    file.close()
