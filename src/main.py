from src.modules.dish_catalog import DishCatalog

import re

MANUAL_NUM = 6 
MAX_COMMANDS_COUNT = 100_000
MAX_WORD_LEN = 64
MIN_WORD_LEN = 1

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

    if not 0 <= commands_count < MAX_COMMANDS_COUNT:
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

            if not len(operands) == 3:
                print("Error: INPUT")
                continue
            try:
                name = operands[1]

                if not parse_name(name):
                    print("Error: INPUT")
                    continue

                if any(ch in operands[2] for ch in ["+", ".", "e"]):
 
                    print("Error: INPUT")
                    continue

                price = int(operands[2])
            except:
                print("Error: INPUT")
                continue

            catalog.put(name, price)

        elif operation == "GET":

            if not len(operands) == 2:
                print("Error: INPUT")
                continue

            try:
                name = operands[1]

                if not parse_name(name):
                    print("Error: INPUT")
                    continue
            except:
                print("Error: INPUT")
                continue

            catalog.get(name)

        elif operation == "DEL":

            if not len(operands) == 2:
                print("Error: INPUT")
                continue
            
            try:
                name = operands[1]

                if not parse_name(name):
                    print("Error: INPUT")
                    continue
            except:
                print("Error: INPUT")
                continue

            catalog.delete(name)

        elif operation == "RANGE":

            if not len(operands) == 3:
                print("Error: INPUT")
                continue

            try:
                low = operands[1]
                high = operands[2]

                if not parse_name(low) or not parse_name(high):
                    print("Error: INPUT")
                    continue
            except:
                print("Error: INPUT")
                continue

            catalog.range(low, high)

        elif operation == "LOWER":

            if not len(operands) == 2:
                print("Error: INPUT")
                continue

            try:
                name = operands[1]

                if not parse_name(name):
                    print("Error: INPUT")
                    continue
            except:
                print("Error: INPUT")
                continue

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

def parse_name(name):

    if not MIN_WORD_LEN <= len(name) <= MAX_WORD_LEN:
        return False

    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        return False

    return True

main()