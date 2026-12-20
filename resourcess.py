import random

RESOURCE_TABLE = [
    ("Iron", 10, 20, "Common"),
    ("Titanium", 15, 50, "Uncommon"),
    ("Crystal", 5, 100, "Rare"),
    ("Fuel Cell", 8, 40, "Common"),
    ("Repair Kit", 10, 60, "Uncommon"),
    ("Alien Artifact", 3, 300, "Legendary"),
]


class Resource:
    def __init__(self, name, weight, value, rarity):
        self.name = name
        self.weight = weight
        self.value = value
        self.rarity = rarity

    def __str__(self):
        return (f"{self.name} (weight: {self.weight}, "
                f"value: {self.value}, {self.rarity})")

    def __repr__(self):
        return (f"Resource(name={self.name!r}, weight={self.weight}, "
                f"value={self.value}, rarity={self.rarity!r})")


def resource_generator():
    while True:
        yield Resource(*random.choice(RESOURCE_TABLE))


class CargoHold:

    def __init__(self, capacity):
        self.capacity = capacity
        self.resources = []

    def add_resource(self, resource):
        if self.get_total_weight() + resource.weight > self.capacity:
            return False
        self.resources.append(resource)
        return True

    def remove_resource(self, resource):
        if resource in self.resources:
            self.resources.remove(resource)
            return True
        return False

    def get_total_weight(self):
        return sum(r.weight for r in self.resources)

    def get_total_value(self):
        return sum(r.value for r in self.resources)

    def show_resources(self):
        print(f"Cargo: {self.get_total_weight()}/{self.capacity}")
        if not self.resources:
            print("Cargo hold is empty.")
            return
        for i, resource in enumerate(self.resources, start=1):
            print(f"  {i}. {resource}")
