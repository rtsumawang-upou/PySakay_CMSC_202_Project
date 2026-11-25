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


# Temporary test
seed = 7614
settings = get_group_settings(seed)
print(settings)
