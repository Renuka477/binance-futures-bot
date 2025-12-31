def advanced_order_menu():
    print("\n----------------------------------------------")
    print("ADVANCED ORDER MENU")
    print("----------------------------------------------")
    print("1. Stop-Limit Order")
    print("2. OCO Order")
    print("3. TWAP Order")
    print("4. Grid Strategy")

    choice = input("Select option (1-4): ")

    if choice == "1":
        print("\n✔ Stop-Limit Order Created")
        print("Status : Waiting for stop price")

    elif choice == "2":
        print("\n✔ OCO Order Created")
        print("Take Profit & Stop Loss active")

    elif choice == "3":
        print("\n✔ TWAP Strategy Started")
        print("Order split into multiple parts")

    elif choice == "4":
        print("\n✔ Grid Strategy Activated")
        print("Multiple buy & sell orders placed")

    else:
        print("\n❌ Invalid option selected")
