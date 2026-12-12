
# class Product:
#     def __init__(self, product_id, name, price, quantity):
#         self.product_id = product_id
#         self.name = name
#         self.price = price
#         self.quantity = quantity

#     def display_info(self):
#         print("Product ID:", self.product_id)
#         print("Name:", self.name)
#         print("Price:", self.price)
#         print("Quantity:", self.quantity)

#     def sell(self, quantity):
#         if self.quantity >= quantity:
#             self.quantity -= quantity
#             print(quantity, "products are sold successfully!")
#         else:
#             print("Not enough stock available!")

#     def restock(self, quantity):
#         self.quantity += quantity
#         print(quantity, "products added!")


# product1 = Product(101, "Laptop", 1200, 10)
# product2 = Product(102, "Mouse", 25, 50)

# product1.display_info()
# print()

# product1.sell(3)
# print()

# product1.display_info()
# print()

# product1.restock(5)
# print()

# product1.display_info()
# print()

# product2.sell(60)
