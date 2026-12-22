
# OOP Library Management System: Food Delivery Tracker

class FoodDelivery:
    def __init__(self, order_id, customer, food, price):
        self.order_id = order_id
        self.customer = customer
        self.food = food
        self.price = price
        self.status = "Pending"

    def display_order(self):
        print("\n--- Food Order Details ---")
        print("Order ID:", self.order_id)
        print("Customer:", self.customer)
        print("Food:", self.food)
        print("Price: Rs.", self.price)
        print("Status:", self.status)

    def update_status(self, status):
        self.status = status
        print("\nOrder status updated successfully!")

    def calculate_total(self):
        return self.price


# Create food delivery objects
order1 = FoodDelivery(101, "Rahul", "Pizza", 250)
order2 = FoodDelivery(102, "Amit", "Burger", 150)
order3 = FoodDelivery(103, "Priya", "Pasta", 200)

# Display orders
order1.display_order()
order2.display_order()
order3.display_order()

# Update delivery status
order1.update_status("Delivered")

# Display updated order
order1.display_order()

# Calculate total order amount
total = order1.calculate_total() + order2.calculate_total() + order3.calculate_total()

print("\nTotal Order Amount: Rs.", total)
