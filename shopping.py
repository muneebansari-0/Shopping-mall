from abc import ABC, abstractmethod
class Product(ABC):
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def get_price(self):
        return self._price

    def get_name(self):
        return self._name

    @abstractmethod
    def calculate_discount(self):
        pass

    def final_price(self):
        return self._price - self.calculate_discount()

class Electronics(Product):
    def calculate_discount(self):
        return self._price * 0.10


class Clothing(Product):
    def calculate_discount(self):
        return self._price * 0.20


class Grocery(Product):
    def calculate_discount(self):
        return self._price * 0.05

class ShoppingCart:
    def __init__(self):
        self.__items = []

    def add_product(self, product):
        self.__items.append(product)
        print(f"{product.get_name()} added to cart")

    def remove_product(self, product_name):
        for item in self.__items:
            if item.get_name() == product_name:
                self.__items.remove(item)
                print(f"{product_name} removed from cart")
                return
        print("Product not found")

    def calculate_total(self):
        total = 0
        for item in self.__items:
            total += item.final_price()
        return total

    def checkout(self):
        print("\n🛒 Checkout Summary")
        for item in self.__items:
            print(f"{item.get_name()} - Final Price: {item.final_price():.2f}")
        print(f"\nTotal Bill: {self.calculate_total():.2f}")
        print("✅ Order Placed Successfully!")

if __name__ == "__main__":
    cart = ShoppingCart()

    p1 = Electronics("Laptop", 100000)
    p2 = Clothing("Jacket", 5000)
    p3 = Grocery("Rice Bag", 3000)

    cart.add_product(p1)
    cart.add_product(p2)
    cart.add_product(p3)

    cart.remove_product("Jacket")

    cart.checkout()
