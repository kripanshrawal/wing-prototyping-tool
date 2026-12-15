'''
WING PROTOTYPING TOOL

Gives preliminary wing properties for an aircraft from these inputs:
    Maximum Takeoff Weight (MTOW),
    Stall Speed, Cruise Speed,
    Maximum theoretical/estimated lift coefficient of the aerofoil,
    Aspect Ratio,
    Taper Ratio,
    Air Density,
    Gravitational Acceleration,
    Dynamic Viscosity of air.

Wing properties calculated:
    Wing Area (S),
    Wing loading (MTOW/S),
    Wingspan (b),
    Mean chord length (c_avg),
    Root and tip chord lengths (c_root, c_tip),
    Mean Aerodynamic Chord (MAC),
    Cruise lift coefficient (c_l_cruise),
    Reynolds number at root, tip and MAC at stall speed and cruise speed

These are steady, fixed-wing preliminary sizing numbers: a baseline skeleton
to refine in XFLR5, not a final design.
'''

import math


# Ask for a number until the input is valid.
def get_number(prompt, required=True, allow_zero=False, min_value=0, max_value=None):
    while True:
        value = input(prompt).strip()
        if value == "":
            if required:
                print("Input cannot be blank. Please enter a value.")
                continue
            return None
        try:
            number = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        if not math.isfinite(number):
            print("Invalid input. Please enter a finite number.")
            continue
        if number < min_value:
            if min_value == 0 and not allow_zero:
                print("Invalid input. Enter a number greater than 0.")
            else:
                print(f"Invalid input. Enter a number greater than or equal to {min_value}.")
            continue
        if number == 0 and not allow_zero:
            print("Invalid input. Number cannot be zero.")
            continue
        if max_value is not None and number > max_value:
            print(f"Invalid input. Enter a number less than or equal to {max_value}.")
            continue
        return number


# Calculate the wing properties.
def calculate_wing_properties(mtow, vstall, vcruise, c_l_max, ar, tr, rho, g, dynamic_viscosity):
    # Wing area (S), sized so the wing reaches c_l_max at stall speed
    s = (2 * mtow * g) / (rho * (vstall**2) * c_l_max)

    # Wingspan (b)
    b = (ar * s)**0.5

    # Mean chord length (c_avg)
    c_avg = s / b

    # Root and tip chord lengths (c_root, c_tip) for a linearly tapered wing
    c_root = (2 * c_avg) / (1 + tr)
    c_tip = tr * c_root

    # Mean Aerodynamic Chord (MAC)
    mac = (2/3) * c_root * ((1 + tr + tr**2) / (1 + tr))

    # Wing loading (MTOW/S), in kg/m²
    wing_loading = mtow / s

    # Cruise lift coefficient (c_l_cruise)
    c_l_cruise = (2 * mtow * g) / (rho * vcruise**2 * s)

    # Reynolds numbers at root, tip and MAC, at stall and cruise speed
    Re_stall_root = (rho * vstall * c_root) / dynamic_viscosity
    Re_cruise_root = (rho * vcruise * c_root) / dynamic_viscosity
    Re_stall_tip = (rho * vstall * c_tip) / dynamic_viscosity
    Re_cruise_tip = (rho * vcruise * c_tip) / dynamic_viscosity
    Re_stall = (rho * vstall * mac) / dynamic_viscosity
    Re_cruise = (rho * vcruise * mac) / dynamic_viscosity

    return {
        "Wing area (m²)": s,
        "Wingspan (m)": b,
        "Mean chord (m)": c_avg,
        "Root chord (m)": c_root,
        "Tip chord (m)": c_tip,
        "MAC (m)": mac,
        "Wing loading (kg/m²)": wing_loading,
        "Cruise Cl": c_l_cruise,
        "Re at stall (root)": Re_stall_root,
        "Re at cruise (root)": Re_cruise_root,
        "Re at stall (tip)": Re_stall_tip,
        "Re at cruise (tip)": Re_cruise_tip,
        "Re at stall (MAC)": Re_stall,
        "Re at cruise (MAC)": Re_cruise,
    }


def main():
    mtow = get_number("Enter your aircraft's Maximum takeoff weight (in kg): ")
    vstall = get_number("Enter your aircraft's target stall speed or minimum flying speed (in m/s): ")
    vcruise = get_number("Enter your aircraft's cruise speed (in m/s): ")
    while vcruise <= vstall:
        print("Cruise speed must be greater than stall speed. Please enter valid stall and cruise speeds.")
        vstall = get_number("Enter your aircraft's target stall speed or minimum flying speed (in m/s): ")
        vcruise = get_number("Enter your aircraft's cruise speed (in m/s): ")
    c_l_max = get_number("Enter your airfoil's maximum lift coefficient: ")
    ar = get_number("Enter your aspect ratio: ")
    tr = get_number("Enter your taper ratio: ", max_value=1.0)

    rho = get_number("Enter your air density (in kg/m^3). Keep blank for standard value: ", required=False)
    if rho is None:
        rho = 1.225  # Standard air density at sea level in kg/m^3
    g = get_number("Enter your gravitational acceleration (in m/s^2). Keep blank for standard value: ", required=False)
    if g is None:
        g = 9.81  # Standard gravitational acceleration in m/s^2
    dynamic_viscosity = get_number("Enter your dynamic viscosity (in Pa.s). Keep blank for standard value: ", required=False)
    if dynamic_viscosity is None:
        dynamic_viscosity = 1.81e-5  # Standard dynamic viscosity of air in Pa.s

    print("\nEntered values:")
    print("MTOW:", mtow, "kg")
    print("Stall speed:", vstall, "m/s")
    print("Cruise speed:", vcruise, "m/s")
    print("Max lift coefficient:", c_l_max)
    print("Aspect ratio:", ar)
    print("Taper ratio:", tr)
    print("Air density:", rho, "kg/m^3")
    print("Gravitational acceleration:", g, "m/s^2")
    print("Dynamic viscosity:", dynamic_viscosity, "Pa.s")

    print("\nEstimating wing properties...")
    wing_properties = calculate_wing_properties(mtow, vstall, vcruise, c_l_max, ar, tr, rho, g, dynamic_viscosity)

    print("\nEstimated wing properties:")
    for key, value in wing_properties.items():
        if key.startswith("Re"):
            print(f"{key}: {value:,.0f}")
        else:
            print(f"{key}: {value:.4f}")

    cl = wing_properties["Cruise Cl"]
    if cl < 0.2:
        print("Note: cruise Cl is low, so the wing is much larger than cruise needs. Consider a higher stall speed or flaps.")
    elif cl > 0.8:
        print("Note: cruise Cl is high, so you're cruising close to stall with little margin.")


if __name__ == "__main__":
    main()
