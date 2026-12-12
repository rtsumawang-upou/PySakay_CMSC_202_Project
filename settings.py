"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

Module: settings.py
Author: Marizen Simon

This module manages the group-specific fare settings,
start screen, and Main Menu input validation.
"""

GROUP_NAME = "Group 12 - PySakay"
GROUP_SEED = 7614

# Author: Marizen Simon
def get_group_settings(seed):
    """
    Calculate the fare settings based on the group seed.

    Parameters:
        seed (int): The group's seed value.

    Returns:
        dict: A dictionary containing:
            - base_fare
            - base_distance
            - extra_km_rate
            - discount_rate
    """
    base_fare = 11 + (seed % 5)
    base_distance = 3 + (seed % 3)
    extra_km_rate = 1.50 + (seed % 4) * 0.25
    discount_rate = (15 + (seed % 3) * 5) / 100

    return {
        "base_fare": base_fare,
        "base_distance": base_distance,
        "extra_km_rate": extra_km_rate,
        "discount_rate": discount_rate
    }

# Author: Marizen Simon
def display_start_screen(seed, settings):
    """
    Display the PySakay project information, group members,
    project roles, and calculated fare rules.

    Parameters:
        seed (int): The group's seed value.
        settings (dict): Fare settings returned by get_group_settings().

    Returns:
        None
    """
    members = [
        ("Jess David Doria", "Team Lead"),
        ("Marizen Simon", "Integration Lead"),
        ("Blessed Valencia", "Data and Files Lead"),
        ("Lea Valdez", "Quality and Testing Lead"),
        ("Kristel Hernandez", "Documentation Lead"),
        ("Jethneil Joem Calayan", "Feature Programmer 1"),
        ("Romilton Sumawang", "Feature Programmer 2"),
        ("Jessamaine Tangoan", "Feature Programmer 3")
    ]

    print("=" * 60)
    print("                PARA PO! JEEPNEY ROUTE FINDER")
    print("                         PySakay")
    print("=" * 60)
    print()

    print(f"Group: {GROUP_NAME}")
    print(f"Group Seed: {seed}")
    print()

    print("GROUP MEMBERS")
    print("-" * 60)

    for name, role in members:
        print(f"{name:<27} {role}")

    print()
    print("FARE RULES")
    print("-" * 60)

    print(
        f"Base Fare:          "
        f"PHP {settings['base_fare']:.2f} for the first "
        f"{settings['base_distance']} km of each ride"
    )

    print(
        f"Additional Fare:    "
        f"PHP {settings['extra_km_rate']:.2f} per extra km"
    )

    print(
        f"Passenger Discount: "
        f"{settings['discount_rate'] * 100:.0f}% "
        f"for students, senior citizens, and PWDs"
    )

    print()
    print("=" * 60)

# Author: Marizen Simon
def get_valid_menu_choice():
    """
    Prompt repeatedly until the user enters a valid Main Menu choice.

    Valid choices are whole numbers from 1 to 5.

    Parameters:
        None

    Returns:
        int: A validated menu choice from 1 to 5.
    """
    while True:
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "":
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if not choice.isascii() or not choice.isdigit():
            print("Invalid input. Please enter a whole number from 1 to 5.")
            continue

        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Invalid choice. Please select an option from 1 to 5.")
            continue

        return choice
