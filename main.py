
class Device:
    def __init__(self, name, price, stock, warranty_period):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty_period = warranty_period

    def display_info(self):
        return f"{self.name} | Price: ${self.price} | Stock: {self.stock} | Warranty: {self.warranty_period} months"

    def __str__(self):
        return self.display_info()

    def apply_discount(self, discount_percentage):
        self.price -= self.price * (discount_percentage / 100)

    def is_available(self, amount):
        return self.stock >= amount

    def reduce_stock(self, amount):
        if self.is_available(amount):
            self.stock -= amount



class Smartphone(Device):
    def __init__(self, name, price, stock, warranty_period, screen_size, battery_life):
        super().__init__(name, price, stock, warranty_period)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def __str__(self):
        return f"{super().__str__()} | Screen: {self.screen_size}\" | Battery: {self.battery_life}h"

    def make_call(self):
        print(f"{self.name} is making a call...")

    def install_app(self):
        print(f"Installing app on {self.name}...")



class Laptop(Device):
    def __init__(self, name, price, stock, warranty_period, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty_period)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def __str__(self):
        return f"{super().__str__()} | RAM: {self.ram_size}GB | CPU: {self.processor_speed}GHz"

    def run_program(self):
        print(f"{self.name} running program...")

    def use_keyboard(self):
        print(f"Typing on {self.name} keyboard...")



class Tablet(Device):
    def __init__(self, name, price, stock, warranty_period, screen_resolution, weight):
        super().__init__(name, price, stock, warranty_period)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def __str__(self):
        return f"{super().__str__()} | Resolution: {self.screen_resolution} | Weight: {self.weight}g"

    def browse_internet(self):
        print(f"{self.name} browsing internet...")

    def use_touchscreen(self):
        print(f"Using touchscreen on {self.name}...")



class Cart:
    def __init__(self):
        self.items = []  # list of (device, amount)
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            self.total_price += device.price * amount
            print("Added to cart")
        else:
            print("Not enough stock")

    def remove_device(self, device, amount):
        for d, a in self.items:
            if d == device:
                remove_amount = min(amount, a)
                self.total_price -= d.price * remove_amount
                self.items.remove((d, a))
                if a > remove_amount:
                    self.items.append((d, a - remove_amount))
                print("Removed from cart")
                return
        print("Device not in cart")

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        if not self.items:
            print("Cart is empty")
            return

        for device, amount in self.items:
            print(f"{device.name} x{amount}")

        print("Total:", self.total_price)

    def checkout(self):
        for device, amount in self.items:
            if not device.is_available(amount):
                print("Checkout failed: not enough stock")
                return

        print("\nReceipt:")
        for device, amount in self.items:
            device.reduce_stock(amount)
            print(f"{device.name} x{amount} = ${device.price * amount}")

        print("TOTAL:", self.total_price)

        self.items.clear()
        self.total_price = 0


# 20 Devices
devices = [
    Smartphone("iPhone 13", 900, 10, 12, 6.1, 20),
    Smartphone("Samsung S23", 850, 8, 12, 6.2, 22),
    Smartphone("Xiaomi 13", 700, 15, 12, 6.36, 24),
    Smartphone("Pixel 7", 750, 6, 12, 6.3, 21),
    Smartphone("OnePlus 11", 780, 9, 12, 6.7, 23),

    Laptop("MacBook Pro", 2000, 5, 24, 16, 3.2),
    Laptop("Dell XPS 13", 1500, 7, 24, 16, 3.0),
    Laptop("HP Spectre", 1400, 6, 24, 16, 2.9),
    Laptop("Lenovo ThinkPad", 1300, 10, 24, 16, 2.8),
    Laptop("Asus ZenBook", 1200, 9, 24, 16, 2.7),

    Tablet("iPad Pro", 1100, 8, 12, "2732x2048", 470),
    Tablet("Samsung Tab S9", 900, 7, 12, "2560x1600", 498),
    Tablet("Xiaomi Pad 6", 500, 12, 12, "2880x1800", 490),
    Tablet("Lenovo Tab P12", 450, 11, 12, "2944x1840", 480),
    Tablet("Huawei MatePad", 600, 9, 12, "2560x1600", 460),

    Smartphone("iPhone 14", 1000, 10, 12, 6.1, 22),
    Laptop("MacBook Air", 1600, 6, 24, 8, 3.0),
    Tablet("iPad Air", 800, 10, 12, "2360x1640", 460),
    Smartphone("Nothing Phone", 650, 7, 12, 6.5, 24),
    Laptop("Acer Swift", 1000, 8, 24, 16, 2.6),
]



cart = Cart()

while True:
    print("\n1. Show Devices")
    print("2. Show Cart")
    print("3. Checkout")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        for i, d in enumerate(devices):
            print(i, d)

        idx = input("Select device index (or Enter to skip): ")
        if idx != "":
            idx = int(idx)
            amount = int(input("Amount: "))
            cart.add_device(devices[idx], amount)

    elif choice == "2":
        cart.print_items()

    elif choice == "3":
        cart.checkout()

    elif choice == "4":
        break