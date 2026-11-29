from pyscript import document, display

elements = {
        "H": ("Hydrogen", 1, 1.008),
        "C": ("Carbon", 6, 12.011),
        "N": ("Nitrogen", 7, 14.007),
        "O": ("Oxygen", 8, 15.999),
        "F": ("Fluorine", 9, 18.998),
        "P": ("Phosphorus", 15, 30.974),
        "S": ("Sulfur", 16, 32.06),
        "CI": ("Chlorine", 17, 35.45),
        "Se": ("Selenium", 34, 78.96),
        "Br": ("Bromine", 35, 79.90),
        "I": ("Iodine", 53, 126.90)
    }

def periodic_element(e):
    element = document.getElementById("periodic_table").value.strip().title()
    not_applicable = elements.get(element, ("Element not found", "-", "-"))
    document.getElementById("output1").innerHTML = f"""
        Symbol: {element}
        <br>
        Element: {not_applicable[0]}
        <br>
        Atomic Number: {not_applicable[1]}
        <br>
        Atomic Mass: {not_applicable[2]}
    """
    element_symbol = document.getElementById("periodic_table").value.strip().title()

