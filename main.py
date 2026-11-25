# PySakay - Para Po! Jeepney Route Finder
# CMSC 202 - Group 12


def get_group_settings(seed):
    """Calculate and return the fare settings based on the group seed."""

    base_fare = 11 + (seed % 5)
    base_distance = 3 + (seed % 3)
    extra_km_rate = 1.50 + (seed % 4) * 0.25
    discount_rate = (15 + (seed % 3) * 5) / 100

    settings = {
        "base_fare": base_fare,
        "base_distance": base_distance,
        "extra_km_rate": extra_km_rate,
        "discount_rate": discount_rate
    }

    return settings

def display_start_screen(seed, settings):
    """Display the project information and calculated group settings."""

    print("=" * 50)
    print("        PARA PO! JEEPNEY ROUTE FINDER")
    print("                    PySakay")
    print("=" * 50)
    print("Group 12")
    print(f"Group Seed: {seed}")
    print()
    print("Fare Settings:")
    print(f"Base Fare: P{settings['base_fare']:.2f}")
    print(f"Base Distance: {settings['base_distance']} km")
    print(f"Extra Fare: P{settings['extra_km_rate']:.2f}/km")
    print(f"Discount: {settings['discount_rate'] * 100:.0f}%")
    print("=" * 50)

def get_valid_menu_choice():
    """Keep asking until the user enters a whole number from 1 to 5."""

    while True:
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "":
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if not choice.isdigit():
            print("Invalid input. Please enter a whole number from 1 to 5.")
            continue

        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Invalid choice. Please select an option from 1 to 5.")
            continue

        return choice

def main_menu():
    """Display the main menu and repeat until the user chooses Exit."""

    running = True

    while running:
        print()
        print("Main Menu")
        print("1. Find a Route")
        print("2. View All Stops")
        print("3. Admin Mode")
        print("4. Most Searched Destinations")
        print("5. Exit")

        menu_choice = get_valid_menu_choice()

        if menu_choice == 1:
            print("Find a Route selected.")

        elif menu_choice == 2:
            print("View All Stops selected.")

        elif menu_choice == 3:
            print("Admin Mode selected.")

        elif menu_choice == 4:
            print("Most Searched Destinations selected.")

        elif menu_choice == 5:
            print("Thank you for using PySakay!")
            running = False

seed = 7614
settings = get_group_settings(seed)

display_start_screen(seed, settings)
main_menu()
