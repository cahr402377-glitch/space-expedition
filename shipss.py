from resourcess import CargoHold


class SpaceShip:
    ships_created = 0  

    def __init__(self, name, max_hp, max_fuel, capacity, fuel_per_travel):
        self.name = name
        self.max_hp = max_hp
        self.max_fuel = max_fuel
        self.fuel_per_travel = fuel_per_travel
        self._hp = max_hp
        self._fuel = max_fuel
        self.cargo = CargoHold(capacity)   
        self.research_points = 0
        self.special_ready = False
        SpaceShip.ships_created += 1

    
    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(value, self.max_hp))

    @property
    def fuel(self):
        return self._fuel

    @fuel.setter
    def fuel(self, value):
        self._fuel = max(0, min(value, self.max_fuel))

    @property
    def capacity(self):
        return self.cargo.capacity

    @capacity.setter
    def capacity(self, value):
        self.cargo.capacity = max(0, value)


    def can_travel(self):
        return self.fuel >= self.fuel_per_travel

    def travel(self):
        if not self.can_travel():
            return False
        self.fuel -= self.fuel_per_travel
        self.special_ready = True
        return True

    def take_damage(self, amount):
        self.hp -= max(0, amount)

    def repair(self, amount):
        self.hp += max(0, amount)

    def refuel(self, amount):
        self.fuel += max(0, amount)

    def is_operational(self):
        return self.hp > 0

    def special(self):
        raise NotImplementedError("Each ship type must implement special()")

    def use_special(self):
        if not self.special_ready:
            return "Special ability is not available. Travel to a planet first."
        self.special_ready = False
        return self.special()

    def use_resource(self, resource):
        if resource.name == "Fuel Cell":
            if self.fuel >= self.max_fuel:
                return "Fuel tank is already full."
            self.refuel(25)
            self.cargo.remove_resource(resource)
            return f"Fuel Cell used. Fuel: {self.fuel}/{self.max_fuel}"
        if resource.name == "Repair Kit":
            if self.hp >= self.max_hp:
                return "Hull is already at full strength."
            self.repair(30)
            self.cargo.remove_resource(resource)
            return f"Repair Kit used. HP: {self.hp}/{self.max_hp}"
        return f"{resource.name} cannot be used."

    def __str__(self):
        return (f"HP: {self.hp}/{self.max_hp} | Fuel: {self.fuel}/{self.max_fuel} "
                f"| Cargo: {self.cargo.get_total_weight()}/{self.capacity}")

    def __repr__(self):
        return (f"{type(self).__name__}(name={self.name!r}, hp={self.hp}, "
                f"fuel={self.fuel}, capacity={self.capacity})")


class Scout(SpaceShip):
    def __init__(self, name):
        super().__init__(name, max_hp=80, max_fuel=150, capacity=50, fuel_per_travel=10)

    def special(self):
        self.refuel(15)
        return f"Scout special: +15 fuel. Fuel: {self.fuel}/{self.max_fuel}"


class CargoShip(SpaceShip):
    def __init__(self, name):
        super().__init__(name, max_hp=150, max_fuel=100, capacity=200, fuel_per_travel=20)

    def special(self):
        self.capacity += 10
        return f"CargoShip special: +10 capacity. Capacity: {self.capacity}"


class ResearchShip(SpaceShip):
    def __init__(self, name):
        super().__init__(name, max_hp=100, max_fuel=120, capacity=100, fuel_per_travel=15)

    def special(self):
        self.research_points += 20
        return f"ResearchShip special: +20 research points. Total: {self.research_points}"


SHIP_TYPES = {
    "1": Scout,
    "2": CargoShip,
    "3": ResearchShip,
}


def create_ship(name):
    print("Available ships:")
    for key, ship_class in SHIP_TYPES.items():
        info = ship_class("preview")
        SpaceShip.ships_created -= 1  
        print(f"  {key}. {ship_class.__name__:<13} HP {info.max_hp}, "
              f"Fuel {info.max_fuel}, Cargo {info.capacity}")
    while True:
        choice = input("Select spaceship: ").strip()
        if choice in SHIP_TYPES:
            ship = SHIP_TYPES[choice](name)
            print(f"{type(ship).__name__} {ship.name} created!")
            print(ship)
            return ship
        print("Invalid choice. Enter 1, 2 or 3.")
