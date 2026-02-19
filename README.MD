# Electronic Device Shopping Cart

##  Project Description

This project implements an **Electronic Device Shopping Cart system** using **Object-Oriented Programming (OOP)** and **inheritance** in Python.

The system simulates an electronics store where users can:

* Browse available devices
* Add devices to a cart
* Remove devices from a cart
* Checkout and purchase devices
* Manage stock automatically

The project demonstrates:

* Classes and objects
* Inheritance
* Method overriding
* Encapsulation
* Cart management logic

---

##  System Design

### Base Class — Device

Represents a general electronic device.

**Attributes:**

* name — device name
* price — device price
* stock — available quantity
* warranty_period — warranty in months

**Methods:**

* display_info() — shows device information
* **str**() — string representation
* apply_discount() — applies price discount
* is_available(amount) — checks availability
* reduce_stock(amount) — decreases stock

---

### Derived Classes

#### Smartphone (inherits Device)

**Additional attributes:**

* screen_size
* battery_life

**Methods:**

* make_call()
* install_app()

---

#### Laptop (inherits Device)

**Additional attributes:**

* ram_size
* processor_speed

**Methods:**

* run_program()
* use_keyboard()

---

#### Tablet (inherits Device)

**Additional attributes:**

* screen_resolution
* weight

**Methods:**

* browse_internet()
* use_touchscreen()

---

### Cart Class

Represents a shopping cart.

**Attributes:**

* items — list of (device, amount)
* total_price — total cost

**Methods:**

* add_device(device, amount)
* remove_device(device, amount)
* get_total_price()
* print_items()
* checkout()

---

##  How to Run the Project

### Steps

1. Clone repository:

```
git clone repo_link
```

2. Open project folder:

```
cd oop_shopman
```

3. Run program:

```
python main.py
```

---

##  Repository Structure

```
oop_shopman/
│── main.py
│── test_cart.py
│── README.md
```

---

##  Test Classes Example (test_cart.py)

```python
from main import Smartphone, Cart

def test_add_device():
    phone = Smartphone("Test Phone", 500, 5, 12, 6.1, 20)
    cart = Cart()
    cart.add_device(phone, 2)
    assert cart.get_total_price() == 1000

def test_stock_reduction():
    phone = Smartphone("Test Phone", 500, 5, 12, 6.1, 20)
    cart = Cart()
    cart.add_device(phone, 2)
    cart.checkout()
    assert phone.stock == 3
```

---

## Sample Input / Output

### Example Run

**Input**

```
1
0
2
3
```

**Output**

```
1. Show Devices
2. Show Cart
3. Checkout

Selected: iPhone 13
Amount: 2

Added to cart

Receipt:
iPhone 13 x2 = 1800
TOTAL: 1800
```

---

## UML Class Diagram (Text Version)

```
Device
 ├── name
 ├── price
 ├── stock
 ├── warranty_period
 ├── display_info()
 ├── apply_discount()
 ├── is_available()
 └── reduce_stock()

Device
 ├── Smartphone
 │    ├── screen_size
 │    └── battery_life
 │
 ├── Laptop
 │    ├── ram_size
 │    └── processor_speed
 │
 └── Tablet
      ├── screen_resolution
      └── weight

Cart
 ├── items
 ├── total_price
 ├── add_device()
 ├── remove_device()
 └── checkout()
```

---

## Features Demonstrated

* Inheritance
* Polymorphism
* Cart logic
* Stock management
* Menu application
* Testing
* UML documentation

---

## Conclusion

This project demonstrates how OOP and inheritance can be used to design a real-world shopping cart system. It shows how different device types share common behavior while extending functionality with specific attributes.
