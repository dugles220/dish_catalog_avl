from src.modules.AVLTree import AVLTree

MAX_PRICE = 1_000_000_000

class DishCatalog:

    def __init__(self):
        self.tree = AVLTree()

    def put(self, name, price):

        if not 0 <= price <= MAX_PRICE:
            print("Error: RANGE")
            return

        self.tree.insert(name, price)
        print("OK")

    def get(self, name):
        node = self.tree.find(name)

        if node is None:
            print("NONE")
        else:
            print(f"VALUE {node.price}")

    def delete(self, name):
        deleted = self.tree.erase(name)

        if deleted:
            print("OK")
        else:
            print("Error: NOT_FOUND")

    def range(self, low, high):
        if low > high:
            print("Error: RANGE")
            return

        items = self.tree.range_items(low, high)

        print(f"ITEMS {len(items)}")

        for item in items:
            print(f"{item.name} {item.price}")

    def lower(self, name):

        node = self.tree.lower_bound(name)

        if node is not None:
            print(f"VALUE {node.name} {node.price}")
        else:
            print("NONE")
