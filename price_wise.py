products = {
    "Home Appliances": {
        "Refrigerator": {"Amazon": 25000, "Flipkart": 24500, "Croma": 26000},
        "Air Conditioner": {"Amazon": 35000, "Flipkart": 34000, "Reliance": 35500}
    },

    "Gadgets": {
        "iPhone 15": {"Amazon": 69999, "Flipkart": 68999, "Croma": 70999},
        "Samsung S24": {"Amazon": 74999, "Flipkart": 73999, "Reliance": 75500}
    }
}

while True:
    print("\n===== PRICE-WISE =====")
    print("1. Home Appliances")
    print("2. Gadgets")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = "Home Appliances"

    elif choice == "2":
        category = "Gadgets"

    elif choice == "3":
        print("Thank you for using Price-Wise!")
        break

    else:
        print("Invalid choice!")
        continue

    print("\nAvailable Products:")
    for product in products[category]:
        print("-", product)

    product_name = input("\nEnter product name: ")

    if product_name in products[category]:
        prices = products[category][product_name]

        print("\nPrice Comparison:")
        for store, price in prices.items():
            print(f"{store}: ₹{price}")

        best_store = min(prices, key=prices.get)

        print(
            f"\nBest Deal: {best_store} - ₹{prices[best_store]}"
        )

    else:
        print("Product not found!")
