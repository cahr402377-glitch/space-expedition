

def sort_by_value(resources):
    return sorted(resources, key=lambda r: r.value, reverse=True)


def filter_valuable(resources, min_value=100):
    return list(filter(lambda r: r.value >= min_value, resources))


def get_names(resources):
    return list(map(lambda r: r.name, resources))


def light_resources(resources, max_weight=10):
    return [r for r in resources if r.weight <= max_weight]


def count_by_type(resources):
    names = get_names(resources)
    return {name: names.count(name) for name in set(names)}


def total_value(resources):
    return sum(r.value for r in resources)


def top_three(resources):
    return sort_by_value(resources)[:3]


def expedition_score(resources, research_points):
    return total_value(resources) + research_points


def show_report(ship, planets_visited, planets_explored, resources_collected):
    resources = ship.cargo.resources
    top = top_three(resources)
    counts = count_by_type(resources)

    print("========== EXPEDITION REPORT ==========")
    print(f"Ship: {ship.name}")
    print(f"Ship type: {type(ship).__name__}")
    print(f"Planets visited: {planets_visited}")
    print(f"Planets explored: {planets_explored}")
    print(f"Resources collected: {resources_collected}")
    print(f"Total resource value: {total_value(resources)}")
    print(f"Research points: {ship.research_points}")
    print(f"Remaining HP: {ship.hp}/{ship.max_hp}")
    print(f"Remaining fuel: {ship.fuel}/{ship.max_fuel}")
    print(f"Cargo weight: {ship.cargo.get_total_weight()}/{ship.capacity}")
    print()
    print("TOP 3 RESOURCES:")
    if top:
        for i, r in enumerate(top, start=1):
            print(f"{i}. {r.name} - {r.value}")
    else:
        print("(none)")
    print()
    print(f"Valuable (100+): {', '.join(get_names(filter_valuable(resources))) or '-'}")
    print(f"Light (weight <= 10): {len(light_resources(resources))}")
    print("By type: " + (", ".join(f"{n} x{c}" for n, c in sorted(counts.items())) or "-"))
    print()
    print(f"Expedition score: {expedition_score(resources, ship.research_points)}")
    print("=======================================")
