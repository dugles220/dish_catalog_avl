from src.modules.dish_catalog import DishCatalog

MANUAL_NUM = 6 

def main():

    print("Course work for option 4.1, created by Kushaev Dmitrii.")

    try:
        init = int(input())
    except:
        print("Error: INPUT")
        return
    if init == MANUAL_NUM:
        print_manual()
        return
    elif init != 1:
        print("Error: COMMAND")
        return


    try:
        commands_count = int(input())
    except:
        print("Error: INPUT")
        return

    if commands_count < 0:
        print("Error: INPUT")
        return

    catalog = DishCatalog()

    for _ in range(commands_count):

        try:
            operands = input().split()
            operation = operands[0]
        except:
            print("Error: INPUT")
            continue


        if operation == "PUT":

            if len(operands) < 3:
                print("Error: INPUT")
                continue
            try:
                name = operands[1]

                if any(ch in operands[2] for ch in ["+", ".", "e"]):
 
                    print("Error: INPUT")
                    continue

                price = int(operands[2])
            except:
                print("Error: INPUT")
                continue

            catalog.put(name, price)

        elif operation == "GET":

            if len(operands) < 2:
                print("Error: INPUT")
                continue

            name = operands[1]

            catalog.get(name)

        elif operation == "DEL":

            if len(operands) < 2:
                print("Error: INPUT")
                continue
            
            name = operands[1]

            catalog.delete(name)

        elif operation == "RANGE":

            if len(operands) < 3:
                print("Error: INPUT")
                continue

            low = operands[1]
            high = operands[2]

            catalog.range(low, high)

        elif operation == "LOWER":

            if len(operands) < 2:
                print("Error: INPUT")
                continue

            name = operands[1]

            catalog.lower(name)

        else:
            print("Error: COMMAND")
         


def print_manual():

    print("PUT name price - add item to the catalog")
    print("GET name - get the price of the item")
    print("DEL name - delete item from the catalog")
    print("RANGE lo hi - get all items whose names are not smaller"
          "than 'lo' and not longer than 'hi'")
    print("LOWER name - get item whose name is not less than 'name'")

main()