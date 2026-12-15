class DeliveryAddress:
    def __init__(self, city, street, building):
        self.city = city
        self.street = street
        self.building = building

    def get_full_address(self):
        return str(self.building) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, code, desc, weight, fee, destination):
        self.__code = code
        self.__desc = ""
        self.__weight = 0
        self.__fee = 0
        self.destination = destination
        self.set_desc(desc)
        self.set_weight(weight)
        self.__set_fee(fee)

    def get_code(self):
        return self.__code

    def get_desc(self):
        return self.__desc

    def set_desc(self, v):
        if v.strip() != "":
            self.__desc = v

    def get_weight(self):
        return self.__weight

    def set_weight(self, v):
        if v > 0:
            self.__weight = v

    def get_fee(self):
        return self.__fee

    def __set_fee(self, v):
        if v > 0:
            self.__fee = v

    def estimated_cost(self):
        return self.__fee + self.__weight * 5

    def update_delivery_fee(self, new_fee):
        self.__set_fee(new_fee)

    def print_shipment(self):
        print("Tracking Code:", self.__code)
        print("Description:", self.__desc)
        print("Weight (Kg) :", self.__weight, "KG")
        print("Delivery Fee (EGY) :", self.__fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost(), "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = []
        for i in range(10):
            self.__shipments.append(None)

    def get_shipment(self, i):
        if 0 <= i < 10:
            return self.__shipments[i]
        return None

    def set_shipment(self, i, s):
        if 0 <= i < 10:
            self.__shipments[i] = s

    def add_shipment(self, s):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = s
                return True
        return False


def read_text(msg):
    t = input(msg)
    while t.strip() == "":
        t = input("Cannot be empty. " + msg)
    return t


def read_num(msg):
    n = int(input(msg))
    while n <= 0:
        n = int(input("Must be greater than 0. " + msg))
    return n


center = DeliveryCenter()

for i in range(1, 4):
    print("\nEnter Shipment", i, "Data")
    code = read_text("Tracking Code: ")
    desc = read_text("Description: ")
    weight = read_num("Weight (Kg) : ")
    fee = read_num("Delivery Fee (EGY) : ")
    address = DeliveryAddress(read_text("City: "), read_text("Street: "), read_num("Building Number: "))
    if center.add_shipment(Shipment(code, desc, weight, fee, address)):
        print("Shipment added successfully.")
    else:
        print("Delivery center is full.")

print("\n--- All Shipments ---")
for i in range(3):
    center.get_shipment(i).print_shipment()
    print()

search = input("Enter a tracking code to search: ")
found = False
for i in range(10):
    s = center.get_shipment(i)
    if s is not None and s.get_code() == search:
        print("Shipment found:", s.get_code(), "-", s.get_desc())
        found = True
if not found:
    print("Shipment not found.")

print("\n--- DeliveryAddress copy ---")
first = DeliveryAddress("Cairo", "Tahrir Street", 15)
second = DeliveryAddress(first.city, first.street, first.building)
second.city = "Giza"
second.building = 20
print("Original:", first.get_full_address())
print("Copy:", second.get_full_address())