products = [
    {"cola": {"price": 1.5, "quantity": 10}},
    {"fanta": {"price": 2.5, "quantity": 5}},
    {"snickers": {"price": 3.5, "quantity": 12}},
    {"water": {"price": 4.5, "quantity": 8}},
    {"beer": {"price": 6.5, "quantity": 5}}
]

# ა. ფუნქცია: ბეჭდავს მხოლოდ პროდუქტების დასახელებებს
def print_names(product_list):
    print("--- პროდუქტების დასახელებები ---")
    for product in product_list:
        for name in product.keys():
            print(name)

# ბ. ფუნქცია: ითვლის თითოეულის ღირებულებას ცალ-ცალკე და ბოლოს საერთო ჯამს
def calculate_values(product_list):
    total_sum = 0
    print("\n--- თითოეული პროდუქტის ღირებულება ---")
    
    for product in product_list:
        for name, details in product.items():
            individual_value = details["price"] * details["quantity"]
            total_sum += individual_value
            print(f"{name}: {individual_value}")
            
    print(f"\nყველა პროდუქტის ღირებულების საერთო ჯამი: {total_sum}")
    return total_sum

# ფუნქციების გამოძახება
print_names(products)
calculate_values(products)
