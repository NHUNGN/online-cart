products = {
    "Hoodie": {
        "price": 45.00,
        "stock": 10,
        "category": "Tops"
    },
    "Jeans": {
        "price": 55.00,
        "stock": 8,
        "category": "Bottoms"
    },
    "T Shirt": {
        "price": 20.00,
        "stock": 15,
        "category": "Tops"
    },
    "Sneakers": {
        "price": 75.00,
        "stock": 5,
        "category": "Shoes"
    },
    "Cap": {
        "price": 15.00,
        "stock": 12,
        "category": "Accessories"
    }
}


categories = ("Tops", "Bottoms", "Shoes", "Accessories")

for product, details in products.items():
    print(product,
          "\nprice: $", details["price"],
          "\nstock:", details["stock"],
          "\ncategory:", details["category"],
          "\n")

affordable_product = []

for product, details in products.items():
    if details["price"] <= 50.00:
        affordable_product.append({
            "product": product,
            "price": details["price"],
            "category": details["category"]
        })
print("There are" , len(affordable_product), "products that are $50 or less.\n", affordable_product)


cart = {}
keep_shopping = True

while keep_shopping:

    # Select category
    no_cat = False

    while not no_cat:
        cat_selection = input("Select a category: ")

        for product, details in products.items():
            if cat_selection in categories and cat_selection == details["category"]:
                no_cat = True
                print(product, "-", details["price"])

        if not no_cat:
            print("There is no valid category.")

    staying_in_category = True

    while staying_in_category:

        # Select product
        while True:
            product_selection = input("Which product would you like to buy? ")

            if product_selection in products and products[product_selection]["category"] == cat_selection:
                stock = products[product_selection]["stock"]
                product_price = products[product_selection]["price"]

                # Validate quantity
                while True:
                    try:
                        product_amount = int(input("How many would you like? "))

                        if product_amount <= 0 or product_amount > stock:
                            print("Please enter a quantity within the available stock:", stock)
                            continue

                        break

                    except ValueError:
                        print("Please enter a valid number.")

                # Add or update cart
                if product_selection in cart:
                    cart[product_selection]["Quantity"] += product_amount

                    cart[product_selection]["Total"] = (
                        cart[product_selection]["Quantity"] * product_price
                    )

                else:
                    cart[product_selection] = {
                        "Product": product_selection,
                        "Price": product_price,
                        "Quantity": product_amount,
                        "Total": product_price * product_amount
                    }

                # Update inventory
                products[product_selection]["stock"] -= product_amount
                break

            else:
                print("Product not found in this category. Try again.")

        # Shopping menu
        while True:
            try:
                print("\n1. Continue shopping in this category")
                print("2. Choose a different category")
                print("3. Checkout")

                shopping_choice = int(input("Select an option: "))

                if shopping_choice == 1:
                    break

                elif shopping_choice == 2:
                    staying_in_category = False
                    break

                elif shopping_choice == 3:
                    keep_shopping = False
                    staying_in_category = False
                    break

                else:
                    print("Please select a valid option.")

            except ValueError:
                print("Invalid. Please choose again.")


def display_cart(cart):
    for product, details in cart.items():
        print(product)
        print("Quantity:", details["Quantity"])
        print("Price:", details["Price"])
        print("Total:", details["Total"])

def calc_subtotal(cart):
    subtotal = 0    
    for product_selection, quantity in cart.items():   
        subtotal += quantity["Total"]
    return subtotal

def apply_discount(subtotal, discount):
    amount_off = subtotal * discount/100
    return subtotal - amount_off


def grand_total(cart, discount):
    subtotal = calc_subtotal(cart)
    discounted = apply_discount(subtotal, discount)
    total_tax = discounted * 8/100
    grand_total = discounted + total_tax
    return grand_total\

def calc_total_quantity(cart):
    total_quantity = 0
    for product, quantity in cart.items():
        total_quantity += quantity["Quantity"]
    return total_quantity

    
    
if len(cart) == 0:
    print("Your cart is empty.")
else:
    print("\n===== SHOPPING CART =====")
    display_cart(cart)
    print("\nSubtotal: $", round(calc_subtotal(cart), 2))
    print("Total Quantity:", calc_total_quantity(cart))
    print("Discount: 15%")
    print("Discount amount: $", round(calc_subtotal(cart) * 15/100,2))
    print("Tax: 8%")
    print("Grand total: $", round(grand_total(cart, 15), 2))







