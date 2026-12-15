class DeliveryAddress:
    def __init__(self, city, street, building):
        self.city = city
        self.street = street
        self.building = building

    def get_full_address(self):
        return str(self.building) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, code, desc, weight, fee, destination, address):
        self.__code = code
        self.__desc = ""
        self.__weight = 0
        self.__fee = 0
        self.__destination = ""
        self.address = address
        self.set_desc(desc)
        self.set_weight(weight)
        self.__set_fee(fee)
        self.set_destination(destination)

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

    def get_destination(self):
        return self.__destination

    def set_destination(self, v):
        if v.strip() != "":
            self.__destination = v

    def estimated_cost(self):
        return self.__fee + self.__weight * 5

    def update_delivery_fee(self, new_fee):
        self.__set_fee(new_fee)

    def print_shipment(self):
        print("Tracking Code :", self.__code)
        print("Description   :", self.__desc)
        print("Weight        :", self.__weight, "KG")
        print("Delivery Fee  :", self.__fee, "EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("Standard Shipment\n")
        super().print_shipment()
        print("Estimated Cost:", self.estimated_cost(), "EGP")


class ExpressShipment(Shipment):
    def __init__(self, code, desc, weight, fee, destination, address, extra):
        super().__init__(code, desc, weight, fee, destination, address)
        self.__extra = 0
        if extra >= 0:
            self.__extra = extra

    def estimated_cost(self):
        return super().estimated_cost() + self.__extra

    def print_shipment(self):
        print("Express Shipment\n")
        super().print_shipment()
        print("Extra Fee     :", self.__extra, "EGP")
        print("Estimated Cost:", self.estimated_cost(), "EGP")


class InternationalShipment(Shipment):
    def __init__(self, code, desc, weight, fee, destination, address, country, customs):
        super().__init__(code, desc, weight, fee, destination, address)
        self.__country = ""
        self.__customs = 0
        if country.strip() != "":
            self.__country = country
        if customs >= 0:
            self.__customs = customs

    def estimated_cost(self):
        return super().estimated_cost() + self.__customs

    def print_shipment(self):
        print("International Shipment\n")
        super().print_shipment()
        print("Destination Country :", self.__country)
        print("Customs Fee         :", self.__customs, "EGP")
        print("Estimated Cost      :", self.estimated_cost(), "EGP")


class DeliveryCenter:
    def __init__(self, name):
        self.name = name
        self.__shipments = []

    def get_shipment(self, i):
        if 0 <= i < len(self.__shipments):
            return self.__shipments[i]
        return None

    def set_shipment(self, i, s):
        if 0 <= i < len(self.__shipments):
            self.__shipments[i] = s

    def add_shipment(self, s):
        if len(self.__shipments) >= 20:
            return False
        self.__shipments.append(s)
        return True

    def find_shipment(self, code):
        for s in self.__shipments:
            if s.get_code() == code:
                return s
        return None

    def remove_shipment(self, code):
        s = self.find_shipment(code)
        if s is None:
            return False
        self.__shipments.remove(s)
        return True

    def print_all_shipments(self):
        print("=" * 40)
        print("Delivery Center :", self.name)
        print("=" * 40)
        for s in self.__shipments:
            s.print_shipment()
            print("\n" + "-" * 40)


def read_text(msg):
    t = input(msg)
    while t.strip() == "":
        t = input("Cannot be empty. " + msg)
    return t


def read_num(msg, minimum):
    n = int(input(msg))
    while n < minimum:
        n = int(input("Too small. " + msg))
    return n


def read_common():
    code = read_text("Tracking Code: ")
    desc = read_text("Description: ")
    weight = read_num("Weight: ", 1)
    fee = read_num("Delivery Fee: ", 1)
    dest = read_text("Destination: ")
    address = DeliveryAddress(read_text("City: "), read_text("Street: "), read_num("Building Number: ", 1))
    return [code, desc, weight, fee, dest, address]


center = DeliveryCenter(read_text("Enter Delivery Center Name: "))

print("\n--- Standard ---")
standard = StandardShipment(*read_common())
print("\n--- Express ---")
express = ExpressShipment(*read_common(), read_num("Extra Fee: ", 0))
print("\n--- International ---")
international = InternationalShipment(*read_common(), read_text("Destination Country: "), read_num("Customs Fee: ", 0))

print()
for s in [standard, express, international]:
    if center.add_shipment(s):
        print("Shipment Added Successfully.")
    else:
        print("Center is full.")

print()
center.print_all_shipments()

found = center.find_shipment(input("\nEnter tracking code to search: "))
if found is None:
    print("Shipment not found.")
else:
    print("Shipment found:", found.get_code(), "-", found.get_desc())

if center.remove_shipment(input("\nEnter tracking code to remove: ")):
    print("Shipment removed.")
else:
    print("Shipment not found.")

print("\nRemaining shipments:")
center.print_all_shipments()
