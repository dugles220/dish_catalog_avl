from src.modules.AVLTree import AVLTree

def test_empty_tree():

    tree = AVLTree()

    assert tree.root is None

def check_invariants(tree):
    def check(node, min_key, max_key):
        if node is None:
            return -1

        assert min_key is None or min_key < node.name
        assert max_key is None or node.name< max_key

        left_height = check(
            node.left, min_key, node.name
        )
        right_height = check(
            node.right, node.name , max_key
        )

        expected_height = 1 + max(
            left_height,
            right_height
        )

        assert node.h == expected_height
        assert abs(left_height - right_height) <= 1

        return expected_height

    check(tree.root, None, None) 

def test_insert():

    tree = AVLTree()

    for key in ["a", "b", "c"]:
        tree.insert(key, 0)
        check_invariants(tree)

    assert tree.find("a") is not None
    assert tree.find("b") is not None
    assert tree.find("c") is not None
    assert tree.root.name == "b"


    tree = AVLTree()

    for key in ["c", "b", "a"]:
        tree.insert(key, 0)
        check_invariants(tree)

    assert tree.find("a") is not None
    assert tree.find("b") is not None
    assert tree.find("c") is not None
    assert tree.root.name == "b"


    tree = AVLTree()

    for key in ["a", "c", "b"]:
        tree.insert(key, 0)
        check_invariants(tree)

    assert tree.find("a") is not None
    assert tree.find("b") is not None
    assert tree.find("c") is not None
    assert tree.root.name == "b"


    tree = AVLTree()

    for key in ["c", "a", "b"]:
        tree.insert(key, 0)
        check_invariants(tree)

    assert tree.find("a") is not None
    assert tree.find("b") is not None
    assert tree.find("c") is not None
    assert tree.root.name == "b"


def test_find_existing_key():

    tree = AVLTree()

    tree.insert("apple", 1)
    tree.insert("orange", 2)
    tree.insert("pinapple", 3)
    check_invariants(tree)

    node = tree.find("apple")

    assert node is not None
    assert node.price == 1

    node = tree.find("pinapple")

    assert node is not None
    assert node.price == 3

    node = tree.find("grapefruit")

    assert node is None

def test_erase():

    tree = AVLTree()

    assert tree.erase("a") is None
    check_invariants(tree)

    def create_tree():

        tree = AVLTree()

        for key in ["a", "b", "c"]:
            tree.insert(key, 0)

        return tree

    tree = create_tree()

    assert tree.erase("a") is not None
    assert tree.find("b") is not None
    assert tree.find("c") is not None
    check_invariants(tree)

    assert tree.erase("b") is not None
    assert tree.find("c") is not None
    check_invariants(tree)

    tree = create_tree()

    assert tree.erase("b") is not None
    assert tree.find("a") is not None
    assert tree.find("c") is not None
    check_invariants(tree)

    assert tree.erase("d")
    check_invariants(tree)

    assert tree.find("a") is not None
    assert tree.find("c") is not None

def test_combined_operations():

    tree = AVLTree()

    for name in ["a", "b", "c", "d", "e", "f", "g"]:
        tree.insert(name, 0)
        check_invariants(tree)

    tree.erase("e")
    check_invariants(tree)
    tree.erase("b")
    check_invariants(tree)
    tree.erase("f")
    check_invariants(tree)
    tree.insert("k", 0)
    check_invariants(tree)
    tree.insert("n", 0)
    check_invariants(tree)
    tree.insert("p", 0)
    check_invariants(tree)
    tree.erase("n")
    check_invariants(tree)
    tree.insert("h", 0)
    check_invariants(tree)
    tree.erase("h")
    check_invariants(tree)
    tree.insert("y", 0)
    check_invariants(tree)
    tree.insert("z", 0)
    check_invariants(tree)
    tree.insert("o", 0)
    check_invariants(tree)
    tree.insert("k", 0)
    check_invariants(tree)
    tree.erase("q")
    check_invariants(tree)

def test_lower_bound():

    tree = AVLTree()
    for name in ["a", "c", "d", "e", "g", "o", "k", "x", "z"]:
        tree.insert(name, 0)

    assert tree.lower_bound("a").name == "a"
    assert tree.lower_bound("b").name == "c"
    assert tree.lower_bound("~") == None
    assert tree.lower_bound("0").name == "a"
    assert tree.lower_bound("f").name == "g"
    assert tree.lower_bound("y").name == "z"
    assert tree.lower_bound("e").name == "e"
    assert tree.lower_bound("j").name == "k"

    tree = AVLTree()

    assert tree.lower_bound("a") == None
    

def test_range_items():

    tree = AVLTree()
    for name in ["a", "c", "d", "e", "g", "o", "k", "x", "z"]:
        tree.insert(name, 0)

    def get_names(items):

        if len(items) == 0:
            return items

        for i in range(len(items)):
            items[i] = items[i].name
        return items

    assert get_names(tree.range_items("a", "d")) == ["a", "c", "d"]
    assert get_names(tree.range_items("a", "z")) == ["a", "c", "d", "e", "g", "k", "o", "x", "z"]
    assert get_names(tree.range_items("0", "1")) == []
    assert get_names(tree.range_items("0", "a")) == ["a"]
    assert get_names(tree.range_items("x", "~")) == ["x", "z"]

    tree = AVLTree()

    assert get_names(tree.range_items("a", "z")) == []


test_range_items()