from src.modules.Node import Node

class AVLTree:

    def __init__(self):
        self.root = None

    def height(self, v):
        return -1 if v is None else v.h

    def fix(self, v):
        v.h = 1 + max(
            self.height(v.left),
            self.height(v.right)
        )

    def balance(self, v):
        return self.height(v.right) - self.height(v.left)

    def _find(self, v, name):
        while v is not None:
            if name == v.name:
                return v
            v = v.left if name < v.name else v.right
        return None

    def find(self, name):
        return self._find(self.root, name)

    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x

        self.fix(x)
        self.fix(y)

        return y

    def rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y

        self.fix(y)
        self.fix(x)

        return x

    def rebalance(self, v):
        self.fix(v)

        if self.balance(v) == 2:
            if self.balance(v.right) < 0:
                v.right = self.rotate_right(v.right)
            return self.rotate_left(v)

        if self.balance(v) == -2:
            if self.balance(v.left) > 0:
                v.left = self.rotate_left(v.left)
            return self.rotate_right(v)

        return v

    def _insert(self, v, name, price):
        if v is None:
            return Node(name, price)

        if name < v.name:
            v.left = self._insert(v.left, name, price)
        elif name > v.name:
            v.right = self._insert(v.right, name, price)
        else:
            v.price = price
            return v

        return self.rebalance(v)

    def insert(self, name, price):
        self.root = self._insert(self.root, name, price)

    def minimum(self, v):
        while v.left is not None:
            v = v.left
        return v

    def _erase(self, v, name):

        if v is None:
            return None, False

        if name < v.name:
            v.left, deleted = self._erase(v.left, name)

        elif name > v.name:
            v.right, deleted = self._erase(v.right, name)

        else:
            deleted = True

            if v.left is None:
                return v.right, deleted

            if v.right is None:
                return v.left, deleted

            replacement = self.minimum(v.right)
            v.name = replacement.name
            v.price = replacement.price
            v.right, _ = self._erase(v.right, replacement.name)

        return self.rebalance(v), deleted


    def erase(self, name):
        self.root, deleted = self._erase(self.root, name)
        return deleted

    def _lower_bound(self, name, v, candidate):

        if v is None:
            return candidate

        if v.name >= name:
            return self._lower_bound(name, v.left, v)
        else:
            return self._lower_bound(name, v.right, candidate)

    def lower_bound(self, name):
        return self._lower_bound(name, self.root, None)

    def range_items(self, low, high):

        items = []

        def range(node):

            if node is None:
                return

            if node.name > low:
                range(node.left)

            if low <= node.name <= high:
                items.append(node)

            if node.name < high:
                range(node.right)

        range(self.root)

        return items