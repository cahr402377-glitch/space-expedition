import random

PLANET_TABLE = [
    ("Mars Prime", "Desert", 10, 15),
    ("Ice World", "Ice", 15, 25),
    ("Volcanus", "Volcanic", 30, 40),
    ("Green Nova", "Forest", 5, 10),
    ("Crystal Moon", "Crystal", 20, 35),
    ("Dark Planet", "Unknown", 40, 60),
]


class Planet:
    def __init__(self, name, planet_type, danger, research_points):
        self.name = name
        self.planet_type = planet_type
        self.danger = danger
        self.research_points = research_points
        self.explored = False

    def __str__(self):
        return (f"{self.name} ({self.planet_type}, danger: {self.danger}, "
                f"research: {self.research_points})")

    def __repr__(self):
        return (f"Planet(name={self.name!r}, planet_type={self.planet_type!r}, "
                f"danger={self.danger}, research_points={self.research_points})")


def planet_generator():
    while True:
        yield Planet(*random.choice(PLANET_TABLE))
