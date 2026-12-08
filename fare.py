"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

Module: fare.py
Author: Romilton Sumawang (Feature Programmer 2, 2026-31159)

Computes the total jeepney fare and a step-by-step fare breakdown
for a given path using our group's seed-based fare settings.
"""

import math

REQUIRED_KEYS = ("base_fare", "base_distance", "extra_km_rate", "discount_rate")


def _is_valid_number(value):
    """
    Check if a value is a normal number (int or float) and not a boolean.

    Parameters:
        value: Any input value we want to check.

    Returns:
        bool: True if value is a real int or float, False otherwise.
    """
    # Author: Romilton Sumawang
    # In Python, True and False are treated as ints, so we rule out booleans here
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _check_settings(settings):
    """
    Make sure the settings dictionary from get_group_settings() has valid values.

    Parameters:
        settings (dict): Dictionary with base_fare, base_distance,
            extra_km_rate, and discount_rate.

    Returns:
        str or None: An error message if something is wrong, or None if all good.
    """
    # Author: Romilton Sumawang
    if not isinstance(settings, dict):
        return "ERROR: Fare settings must be a dictionary."

    for key in REQUIRED_KEYS:
        if key not in settings:
            return f"ERROR: Missing fare setting '{key}'."
        if not _is_valid_number(settings[key]):
            return f"ERROR: Fare setting '{key}' must be a valid number."

    if settings["base_fare"] < 0 or settings["extra_km_rate"] < 0:
        return "ERROR: Fare rates cannot be negative."

    if settings["base_distance"] <= 0:
        return "ERROR: Base distance must be greater than 0."

    if not (0 <= settings["discount_rate"] <= 1):
        return "ERROR: Discount rate must be between 0 and 1."

    return None


def calculate_path_fare_and_breakdown(list_of_ride_distances, is_discounted, settings):
    """
    Compute the total fare for a full path and build a step-by-step breakdown.

    Every transfer starts a fresh fare calculation. Rides up to the base
    distance pay the full base fare, and any extra fraction of a kilometer
    is rounded up to 1 whole km. If the passenger qualifies for a discount
    (student, senior citizen, or PWD), it is applied to each ride separately.
    All final fares are rounded to 2 decimal places.

    Parameters:
        list_of_ride_distances (list of float): Distance in km for each ride
            in the path (from rides.split_path_into_rides()).
        is_discounted (bool): True if the passenger gets a discount, False if regular.
        settings (dict): Group fare settings from settings.get_group_settings().

    Returns:
        dict: Contains two keys:
            - "total_fare" (float or int): Total fare rounded to 2 decimal places,
              or -1 if an error happened. Callers should skip paths with -1 so
              they do not accidentally rank as the cheapest route.
            - "breakdown" (list of str): Readable lines showing how the fare was
              computed, or a single-item list with the error message.
    """
    # Author: Romilton Sumawang

    # Step 1: Check the inputs first so bad data does not crash the program
    if not isinstance(list_of_ride_distances, list):
        return {
            "total_fare": -1,
            "breakdown": ["ERROR: Ride distances must be inside a list."]
        }

    if len(list_of_ride_distances) == 0:
        return {
            "total_fare": -1,
            "breakdown": ["ERROR: Path contains no rides."]
        }

    if not isinstance(is_discounted, bool):
        return {
            "total_fare": -1,
            "breakdown": ["ERROR: Discount status must be True or False."]
        }

    settings_error = _check_settings(settings)
    if settings_error is not None:
        return {"total_fare": -1, "breakdown": [settings_error]}

    # Step 2: Set up running totals and pull values from the settings dictionary
    total_path_fare = 0.00
    breakdown = []
    ride_number = 1

    base_fare = settings["base_fare"]
    base_distance = settings["base_distance"]
    extra_km_rate = settings["extra_km_rate"]
    discount_rate = settings["discount_rate"]

    # Step 3: Go through each ride one by one
    for raw_distance in list_of_ride_distances:
        if not _is_valid_number(raw_distance) or raw_distance <= 0:
            return {
                "total_fare": -1,
                "breakdown": ["ERROR: Invalid ride distance: must be greater than 0."]
            }

        # Round to 1 decimal place first to clear out Python float noise
        # (for example, 1.6 + 2.7 + 2.7 turning into 7.000000000000001)
        distance = round(raw_distance, 1)

        # Compute the regular fare for this ride
        if distance <= base_distance:
            ride_regular_fare = float(base_fare)
            breakdown.append(
                f"Ride {ride_number} ({distance:.1f} km): Base fare PHP {base_fare:.2f}"
            )
        else:
            # Round again so the extra distance stays clean for math.ceil and display
            extra_distance = round(distance - base_distance, 1)
            payable_extra_km = math.ceil(extra_distance)

            extra_charge = payable_extra_km * extra_km_rate
            ride_regular_fare = float(base_fare + extra_charge)

            breakdown.append(
                f"Ride {ride_number} ({distance:.1f} km): {extra_distance:.1f} extra km "
                f"counted as {payable_extra_km} km. "
                f"PHP {base_fare:.2f} + ({payable_extra_km} * PHP {extra_km_rate:.2f}) = "
                f"PHP {ride_regular_fare:.2f}"
            )

        # Apply the discount per ride if needed, then round to 2 decimal places
        # so we avoid float drift like 21 * 0.85 becoming 17.849999...
        if is_discounted:
            discount_amount = ride_regular_fare * discount_rate
            final_ride_fare = round(ride_regular_fare - discount_amount, 2)
            breakdown.append(
                f"   -> Discount applied: PHP {ride_regular_fare:.2f} "
                f"less {discount_rate * 100:.0f}% = PHP {final_ride_fare:.2f}"
            )
        else:
            final_ride_fare = round(ride_regular_fare, 2)

        total_path_fare += final_ride_fare
        ride_number += 1

    # Step 4: Wrap up the final total and return the result dictionary
    total_path_fare = round(total_path_fare, 2)
    breakdown.append("--------------------------------")
    breakdown.append(f"Total Path Fare: PHP {total_path_fare:.2f}")

    return {
        "total_fare": total_path_fare,
        "breakdown": breakdown
    }


def _run_self_tests():
    """
    Run our Design Doc test cases (TC-01 to TC-05) plus the transfer samples.

    Parameters:
        None

    Returns:
        None
    """
    # Author: Romilton Sumawang
    from settings import GROUP_SEED, get_group_settings

    settings = get_group_settings(GROUP_SEED)

    test_cases = [
        ("TC-01 (4.9 km Discounted)", [4.9], True, 16.15),
        ("TC-02 (3.04 km Regular)", [3.04], False, 15.00),
        ("TC-03 (Float Noise 7.0...1)", [7.000000000000001], False, 23.00),
        ("TC-04 (Negative Distance)", [-2.0], False, -1),
        ("TC-05 (Empty List)", [], False, -1),
        ("Multi-ride Transfer (Regular)", [1.9, 4.3], False, 34.00),
        ("Multi-ride Transfer (Discounted)", [1.9, 4.3], True, 28.90),
    ]

    for label, distances, discounted, expected_total in test_cases:
        result = calculate_path_fare_and_breakdown(distances, discounted, settings)
        assert result["total_fare"] == expected_total, (
            f"{label} failed: expected {expected_total}, got {result['total_fare']}"
        )
        print(f"PASS - {label}: total_fare = {result['total_fare']}")
        for line in result["breakdown"]:
            print(f"  {line}")
        print()


if __name__ == "__main__":
    _run_self_tests()
