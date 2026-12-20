from expeditionn import Expedition
from shipss import create_ship


def main():
    print("Welcome to Space Expedition!")
    name = ""
    while not name:
        name = input("Enter spaceship name: ").strip()
    ship = create_ship(name)
    Expedition(ship).run()


if __name__ == "__main__":
    main()
