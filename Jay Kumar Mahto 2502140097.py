# Cafeteria / Canteen Order Manager
#Submitted By:- Jay Kumar Mahto EnNo. 2502140097
menu = {"Burger":100, "Pizza":200, "Coke":40, "Coffee":50}
orders = []

while True:
    print("\n1.Add 2.View 3.Delete 4.Report 5.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        items, total = [], 0
        print("Menu:", menu)
        while True:
            item = input("Item (Type done to stop): ").capitalize()
            if item.lower() == "done": break
            if item in menu:
                q = int(input("Qty: "))
                items.append((item, q))
                total += menu[item]*q
            else: print("Not in menu")
        orders.append({"id":len(orders)+1,"items":items,"total":total})
        print("Order added, Total =", total)

    elif ch == "2":
        if not orders: print("No orders"); continue
        for o in orders:
            print("\nOrder", o["id"])
            for i,q in o["items"]: print(i,"x",q)
            print("Total:",o["total"])

    elif ch == "3":
        oid = int(input("Order ID: "))
        orders = [o for o in orders if o["id"]!=oid]
        print("Deleted (if existed)")

    elif ch == "4":
        if not orders: print("No data"); continue
        total = sum(o["total"] for o in orders)
        print("Total Sales:", total, " Avg:", round(total/len(orders),2))

    elif ch == "5":
        print("Goodbye!"); break
    else:
        print("Invalid choice")
