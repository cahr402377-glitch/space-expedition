import random
import analyticss
from decoratorss import log_action, timer
from planetss import planet_generator
from resourcess import resource_generator

MENU = """
===================================
         SPACE EXPEDITION
===================================
1. Travel to a new planet
2. Explore current planet
3. Show spaceship status
4. Show cargo hold
5. Use resource
6. Use special ability
7. Show expedition statistics
0. Finish expedition"""


class Expedition:
    def __init__(self, ship):
        self.ship = ship
        self.planets = planet_generator()
        self.resource_gen = resource_generator()
        self.current_planet = None
        self.planets_visited = 0
        self.planets_explored = 0
        self.resources_collected = 0

    @log_action
    def travel(self):
        ship = self.ship
        if not ship.can_travel():
            print(f"Not enough fuel! Need {ship.fuel_per_travel}, have {ship.fuel}.")
            return False
        planet = next(self.planets)
        print(f"Traveling to {planet.name}...")
        ship.travel()
        self.current_planet = planet
        self.planets_visited += 1
        print(f"Fuel consumed: {ship.fuel_per_travel} | Remaining fuel: {ship.fuel}")
        return True

    @timer
    @log_action
    def explore_planet(self):
        ship, planet = self.ship, self.current_planet
        if planet is None:
            print("No planet to explore. Travel to a planet first.")
            return False
        if planet.explored:
            print(f"{planet.name} is already explored. Travel to a new planet.")
            return False

        planet.explored = True
        self.planets_explored += 1
        print(f"Exploring {planet.name}...")

        damage = random.randint(0, planet.danger)
        ship.take_damage(damage)
        print(f"Danger level: {planet.danger} | Hull damage: {damage}")

        if not ship.is_operational():
            print("The ship was destroyed during exploration!")
            return False

        found = [next(self.resource_gen) for _ in range(random.randint(1, 3))]
        left_behind = []
        for resource in found:
            if ship.cargo.add_resource(resource):
                self.resources_collected += 1
            else:
                left_behind.append(resource)

        stored = [r for r in found if r not in left_behind]
        print("Resources found: " + (", ".join(r.name for r in stored) or "none"))
        if left_behind:
            print("No space in cargo for: " + ", ".join(r.name for r in left_behind))

        ship.research_points += planet.research_points
        print(f"Research points earned: {planet.research_points}")
        return True

    def show_status(self):
        ship = self.ship
        print(f"{type(ship).__name__} {ship.name}")
        print(ship)
        if self.current_planet:
            print(f"Current planet: {self.current_planet}")
        else:
            print("Current planet: none")
        print(f"Special ability: {'ready' if ship.special_ready else 'not available'}")

    def use_resource(self):
        cargo = self.ship.cargo
        if not cargo.resources:
            print("Cargo hold is empty.")
            return
        cargo.show_resources()
        choice = input("Choose resource number (Enter to cancel): ").strip()
        if not choice:
            return
        if not choice.isdigit() or not 1 <= int(choice) <= len(cargo.resources):
            print("Invalid resource number.")
            return
        print(self.ship.use_resource(cargo.resources[int(choice) - 1]))

    def show_statistics(self):
        analyticss.show_report(self.ship, self.planets_visited,
                              self.planets_explored, self.resources_collected)

    def run(self):
        while True:
            print(MENU)
            try:
                choice = input("Select action: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nInput closed. Finishing expedition.")
                break

            if choice == "1":
                self.travel()
            elif choice == "2":
                self.explore_planet()
            elif choice == "3":
                self.show_status()
            elif choice == "4":
                self.ship.cargo.show_resources()
            elif choice == "5":
                self.use_resource()
            elif choice == "6":
                print(self.ship.use_special())
            elif choice == "7":
                self.show_statistics()
            elif choice == "0":
                print("Expedition finished by the captain.")
                break
            else:
                print("Invalid option. Please choose from the menu.")
                continue

            if not self.ship.is_operational():
                print("Hull integrity is 0. Expedition ends automatically.")
                break

        print()
        self.show_statistics()
