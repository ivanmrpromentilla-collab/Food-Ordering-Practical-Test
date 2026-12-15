from abc import ABC, abstractmethod


class Payment(ABC):
    def __init__(self, customer_name, food_item, quantity, unit_price):
        self.__customer_name = customer_name
        self.__food_item = food_item
        self.__quantity = int(quantity)
        self.__unit_price = float(unit_price)

    def get_customer_name(self):
        return self.__customer_name

    def get_food_item(self):
        return self.__food_item

    def get_quantity(self):
        return self.__quantity

    def get_unit_price(self):
        return self.__unit_price

    def get_total_amount(self):
        return self.__quantity * self.__unit_price

    def display_order(self):
        print(f"Customer: {self.get_customer_name()}")
        print(f"Food Item: {self.get_food_item()}")
        print(f"Quantity: {self.get_quantity()}")
        print(f"Unit Price: PHP {self.get_unit_price():.0f}")
        print(f"Total Amount: PHP {self.get_total_amount():.0f}")

    @abstractmethod
    def process_payment(self):
        pass


class CashPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, cash_received):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.cash_received = float(cash_received)

    def process_payment(self):
        total = self.get_total_amount()
        change = self.cash_received - total
        print("Payment Method: Cash")
        print(f"Payment Details: Cash Received: PHP {self.cash_received:.2f}, Change: PHP {change:.2f}")
        print("Payment successful!\n")


class GCashPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, reference_number):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.reference_number = reference_number

    def process_payment(self):
        print("Payment Method: GCash")
        print(f"Payment Details: Reference Number: {self.reference_number}")
        print("Payment successful!\n")


class CardPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, card_type):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.card_type = card_type

    def process_payment(self):
        print("Payment Method: Card")
        print(f"Payment Details: Card Type: {self.card_type}")
        print("Payment successful!\n")


menu = {
    "1": ("Chicken Burger", 120),
    "2": ("Pepperoni Pizza", 250),
    "3": ("Carbonara", 180),
}

print("FOOD ORDERING AND PAYMENT SYSTEM")
print("FOOD MENU")
print("1. Chicken Burger - PHP 120")
print("2. Pepperoni Pizza - PHP 250")
print("3. Carbonara - PHP 180\n")

orders = []

print("CASH ORDER")
customer_name1 = input("Enter customer name: ")
choice1 = input("Select food item (1-3): ")
quantity1 = int(input("Enter quantity: "))
food_item1, unit_price1 = menu[choice1]
total1 = quantity1 * unit_price1
print(f"Total Amount: PHP {total1}")
cash_received1 = float(input("Enter cash received: "))
while cash_received1 < total1:
    print("Insufficient cash. Enter an amount equal to or greater than the total.")
    cash_received1 = float(input("Enter cash received: "))
orders.append(CashPayment(customer_name1, food_item1, quantity1, unit_price1, cash_received1))

print("GCASH ORDER\n")
customer_name2 = input("Enter customer name: ")
choice2 = input("Select food item (1-3): ")
quantity2 = int(input("Enter quantity: "))
food_item2, unit_price2 = menu[choice2]
total2 = quantity2 * unit_price2
print(f"Total Amount: PHP {total2}")
reference_number2 = input("Enter GCash reference number: ")
orders.append(GCashPayment(customer_name2, food_item2, quantity2, unit_price2, reference_number2))

print("\nCARD ORDER")
customer_name3 = input("Enter customer name: ")
choice3 = input("Select food item (1-3): ")
quantity3 = int(input("Enter quantity: "))
food_item3, unit_price3 = menu[choice3]
total3 = quantity3 * unit_price3
print(f"Total Amount: PHP {total3}")
card_type3 = input("Enter card type (Visa/Mastercard): ")
orders.append(CardPayment(customer_name3, food_item3, quantity3, unit_price3, card_type3))

print("\nORDER SUMMARY")
for order in orders:
    order.display_order()
    order.process_payment()

print("END")
