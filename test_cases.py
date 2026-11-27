from main import process_order, INITIAL_STOCK

def run_tests():
    stock = [10, 5, 0, 0]
    bill = process_order(stock, [("idli", 2), ("dosa", 1)])
    assert bill == 80
    assert stock == [8, 4, 0, 0]
    before = stock.copy()
    rejected = process_order(stock, [("idli", 2), ("dosa", 99)])
    assert rejected is None
    assert stock == before
    duplicate_stock = [5, 0, 0, 0]
    duplicate_result = process_order(duplicate_stock, [("idli", 4), ("idli", 4)])
    assert duplicate_result is None
    assert duplicate_stock == [5, 0, 0, 0]
    assert INITIAL_STOCK == [30, 20, 15, 10]
    print("All canteen stock tests passed.")

if __name__ == "__main__":
    run_tests()
