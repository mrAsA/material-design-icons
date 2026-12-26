color_values = {
    "black": 0, 
    "brown": 1, 
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9
}

color_tolerance ={
    "grey": " ±0.05%",
    "violet": " ±0.1%",
    "blue": " ±0.25%",
    "green": " ±0.5%",
    "brown": " ±1%",
    "red": " ±2%",
    "gold": " ±5%",
    "silver": " ±10%"
}

def label_decoder(colors):
    resistor, resistor_ohms, resistor_value = "", "", ""
    counter, val_mult = 0, 0

    val_count = 2 if len(colors) > 4 else 1

    if len(colors) == 1:
        return "0 ohms"

    while counter <= val_count:
        resistor_value += str(color_values[colors[counter]])
        counter += 1

    resistor_multiplier = 10 ** color_values[colors[-2]]
    resistor_tolerance = color_tolerance[colors[-1]]

    val_mult = int(resistor_value) * resistor_multiplier
    if val_mult / 1e6 >= 1:
        val_mult_z = val_mult / 1e6
        val_mult = int(val_mult_z) if val_mult_z.is_integer() else val_mult_z
        resistor_ohms = str(val_mult) + " megaohms"
    elif val_mult / 1e3 >= 1:
        val_mult_z = val_mult / 1e3
        val_mult = int(val_mult_z) if val_mult_z.is_integer() else val_mult_z
        resistor_ohms = str(val_mult) + " kiloohms"
    else:
        resistor_ohms = str(val_mult) + " ohms"

    resistor = resistor_ohms + resistor_tolerance

    return resistor





        