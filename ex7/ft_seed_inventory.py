def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if seed_type == "tomato" and unit == "packets":
        print(f"Tomato seeds: {quantity} {unit} avaible")
    elif seed_type == "carrot" and unit == "grams":
        print(f"Carrot seeds: {quantity} {unit} total")
    elif seed_type == "lettuce" and unit == "area":
        print(f"Lettuce seeds: covers {quantity} square meters")
    else:
        print("Unkown seed type or unit.")

ft_seed_inventory("tomato", 15, "packets")
ft_seed_inventory("carrot", 15, "grams")
ft_seed_inventory("lettuce", 15, "area")
ft_seed_inventory("lettuce", 15, "ara")

