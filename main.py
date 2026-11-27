# Project 10: Smart Canteen Order and Stock Management

MENU_ITEMS = ["idli", "dosa", "juice", "sandwich"]
PRICES = [20, 40, 25, 50]
INITIAL_STOCK = [30, 20, 15, 10]

def find_item(item):
    for i in range(len(MENU_ITEMS)):
        if MENU_ITEMS[i] == item:
            return i
    return -1

def process_order(stock, order):
    # order is a list of (item_name, quantity) tuples.
    total = 0
    temporary_stock = stock.copy()
    # Validate the complete order, including repeated item names, first.
    for item, quantity in order:
        index = find_item(item)
        if index == -1 or quantity <= 0 or quantity > temporary_stock[index]:
            return None
        temporary_stock[index] = temporary_stock[index] - quantity
        total = total + PRICES[index] * quantity
    # Commit stock changes only after the complete order is valid.
    for i in range(len(stock)):
        stock[i] = temporary_stock[i]
    return total

def main():
    stock = INITIAL_STOCK.copy()
    total_sales = 0
    orders_processed = 0
    while True:
        print("\nMENU")
        for i in range(len(MENU_ITEMS)):
            print(MENU_ITEMS[i], "- Rs.", PRICES[i], "| Available:", stock[i])
        print("Type 'done' as item name to finish.")
        order = []
        while True:
            item = input("Item name: ").lower()
            if item == "done":
                break
            if find_item(item) == -1:
                print("Item not found.")
                continue
            quantity = int(input("Quantity: "))
            order.append((item, quantity))
        if len(order) == 0:
            print("Empty order.")
        else:
            bill = process_order(stock, order)
            if bill is None:
                print("Order rejected. Check quantities and stock.")
            else:
                print("Order accepted. Bill: Rs.", bill)
                total_sales = total_sales + bill
                orders_processed = orders_processed + 1
        again = input("Process another customer? (yes/no): ").lower()
        if again != "yes":
            break
    print("\nDAILY SUMMARY")
    print("Orders processed:", orders_processed)
    print("Total sales: Rs.", total_sales)
    print("Remaining stock:")
    for i in range(len(MENU_ITEMS)):
        print(MENU_ITEMS[i], ":", stock[i])

if __name__ == "__main__":
    main()
