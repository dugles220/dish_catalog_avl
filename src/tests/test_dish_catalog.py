from src.modules.dish_catalog import DishCatalog

def test_put(capsys):
    catalog = DishCatalog()

    catalog.put("apple", 100)

    captured = capsys.readouterr()
    assert captured.out == "OK\n"



def test_get_existing(capsys):
    catalog = DishCatalog()
    catalog.put("apple", 100)

    catalog.get("apple")

    captured = capsys.readouterr()
    assert captured.out == "OK\nVALUE 100\n"


def test_get_missing(capsys):
    catalog = DishCatalog()

    catalog.get("apple")

    captured = capsys.readouterr()
    assert captured.out == "NONE\n"


def test_delete(capsys):
    catalog = DishCatalog()
    catalog.put("apple", 100)

    catalog.delete("apple")

    captured = capsys.readouterr()
    assert captured.out == "OK\nOK\n"

    catalog.get("apple")

    captured = capsys.readouterr()
    assert captured.out == "NONE\n"

def test_range(capsys):

    catalog = DishCatalog()

    catalog.put("a", 0)
    catalog.put("b", 1)
    catalog.put("c", 2)

    captured = capsys.readouterr()
    assert captured.out == "OK\nOK\nOK\n"

    catalog.range("a", "c")

    captured = capsys.readouterr()
    assert captured.out == "ITEMS 3\na 0\nb 1\nc 2\n"

    catalog.range("c", "a")

    captured = capsys.readouterr()
    assert captured.out == "Error: RANGE\n"

    catalog.range("e", "g")

    captured = capsys.readouterr()
    assert captured.out == "ITEMS 0\n"

def test_lower(capsys):

    catalog = DishCatalog()

    catalog.put("a", 0)
    catalog.put("b", 1)
    catalog.put("c", 2)

    captured = capsys.readouterr()
    assert captured.out == "OK\nOK\nOK\n"

    catalog.lower("d")

    captured = capsys.readouterr()
    assert captured.out == "NONE\n"

    catalog.lower("b")

    captured = capsys.readouterr()
    assert captured.out == "VALUE b 1\n"