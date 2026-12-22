import math
import tkinter as tk

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"

UNIT_CATEGORIES = {
    "Length": {
        "Meter": 1.0,
        "Kilometer": 1000.0,
        "Centimeter": 0.01,
        "Millimeter": 0.001,
        "Mile": 1609.344,
        "Foot": 0.3048,
        "Inch": 0.0254,
    },
    "Weight": {
        "Kilogram": 1.0,
        "Gram": 0.001,
        "Milligram": 0.000001,
        "Pound": 0.45359237,
        "Ounce": 0.028349523125,
    },
    "Temperature": {
        "Celsius",
        "Fahrenheit",
        "Kelvin",
    },
    "Speed": {
        "Meter/Second": 1.0,
        "Kilometer/Hour": 0.2777777777777778,
        "Mile/Hour": 0.44704,
        "Foot/Second": 0.3048,
        "Knot": 0.5144444444444445,
    },
    "Area": {
        "Square Meter": 1.0,
        "Square Kilometer": 1000000.0,
        "Square Centimeter": 0.0001,
        "Square Foot": 0.09290304,
        "Square Inch": 0.00064516,
        "Acre": 4046.8564224,
        "Hectare": 10000.0,
    },
    "Volume": {
        "Liter": 1.0,
        "Milliliter": 0.001,
        "Cubic Meter": 1000.0,
        "Cubic Centimeter": 0.001,
        "Gallon": 3.785411784,
        "Cup": 0.2365882365,
    },
}


def convert_temperature(value, from_unit, to_unit):
    if from_unit == "Fahrenheit":
        celsius = (value - 32.0) * (5.0 / 9.0)
    elif from_unit == "Kelvin":
        celsius = value - 273.15
    else:
        celsius = value

    if celsius < -273.15 and not math.isclose(
        celsius, -273.15, rel_tol=0.0, abs_tol=1e-12
    ):
        raise ValueError("Temperature cannot be below absolute zero.")
    celsius = max(celsius, -273.15)

    if to_unit == "Fahrenheit":
        return celsius * (9.0 / 5.0) + 32.0
    if to_unit == "Kelvin":
        return celsius + 273.15
    return celsius


def show_unit_converter(content):
    """Render the unit converter inside an existing Tkinter content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    card = tk.Frame(content, bg=CARD, padx=24, pady=20)
    card.pack(fill="both", expand=True, padx=24, pady=18)

    tk.Label(
        card,
        text="Unit Converter",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(anchor="w")
    tk.Label(
        card,
        text="Convert length, weight, temperature, speed, area, and volume values.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(4, 14))

    tk.Label(
        card,
        text="CATEGORY",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(0, 7))

    category = tk.StringVar(master=content, value="Length")
    category_menu = tk.OptionMenu(
        card,
        category,
        *UNIT_CATEGORIES.keys()
    )
    category_menu.configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        highlightthickness=0,
        relief="flat",
        anchor="w",
        font=("Segoe UI", 11),
        padx=10,
        pady=8,
        cursor="hand2"
    )
    category_menu["menu"].configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=ACCENT,
        activeforeground=BACKGROUND,
        relief="flat",
        font=("Segoe UI", 10)
    )
    add_hover_effect(category_menu)
    category_menu.pack(fill="x")

    unit_row = tk.Frame(card, bg=CARD)
    unit_row.pack(fill="x", pady=(12, 0))
    unit_row.grid_columnconfigure(0, weight=1)
    unit_row.grid_columnconfigure(1, weight=1)

    from_field = tk.Frame(unit_row, bg=CARD)
    from_field.grid(row=0, column=0, sticky="ew", padx=(0, 8))
    to_field = tk.Frame(unit_row, bg=CARD)
    to_field.grid(row=0, column=1, sticky="ew", padx=(8, 0))

    for field, label_text in (
        (from_field, "FROM UNIT"),
        (to_field, "TO UNIT")
    ):
        tk.Label(
            field,
            text=label_text,
            bg=CARD,
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 7))

    from_unit = tk.StringVar(master=content)
    to_unit = tk.StringVar(master=content)
    from_menu = None
    to_menu = None

    def style_menu(menu):
        menu.configure(
            bg=INPUT_BACKGROUND,
            fg="white",
            activebackground="#343C50",
            activeforeground="white",
            highlightthickness=0,
            relief="flat",
            anchor="w",
            font=("Segoe UI", 11),
            padx=10,
            pady=8,
            cursor="hand2"
        )
        menu["menu"].configure(
            bg=INPUT_BACKGROUND,
            fg="white",
            activebackground=ACCENT,
            activeforeground=BACKGROUND,
            relief="flat",
            font=("Segoe UI", 10)
        )
        add_hover_effect(menu)

    def update_units(*_):
        nonlocal from_menu, to_menu

        if from_menu is not None:
            from_menu.destroy()
        if to_menu is not None:
            to_menu.destroy()

        units = UNIT_CATEGORIES[category.get()]
        if isinstance(units, set):
            unit_names = sorted(units)
        else:
            unit_names = list(units.keys())

        from_unit.set(unit_names[0])
        to_unit.set(unit_names[1] if len(unit_names) > 1 else unit_names[0])

        from_menu = tk.OptionMenu(from_field, from_unit, *unit_names)
        style_menu(from_menu)
        from_menu.pack(fill="x")

        to_menu = tk.OptionMenu(to_field, to_unit, *unit_names)
        style_menu(to_menu)
        to_menu.pack(fill="x")

    update_units()

    tk.Label(
        card,
        text="VALUE",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(12, 5))
    value_entry = tk.Entry(
        card,
        bg=INPUT_BACKGROUND,
        fg="white",
        insertbackground="white",
        relief="flat",
        font=("Segoe UI", 13),
        highlightthickness=1,
        highlightbackground="#343C50",
        highlightcolor=ACCENT
    )
    value_entry.pack(fill="x", ipady=6)

    result_label = tk.Label(
        card,
        text="Your converted value will appear here.",
        bg=BACKGROUND,
        fg=ACCENT,
        anchor="w",
        justify="left",
        padx=16,
        pady=10,
        font=("Segoe UI", 15, "bold")
    )
    result_label.pack(fill="x", pady=(14, 10))

    status_frame = tk.Frame(card, bg=CARD)
    status_frame.pack(fill="x")
    status_label = tk.Label(
        status_frame,
        text="",
        bg=CARD,
        fg="#FF8A8A",
        font=("Segoe UI", 10)
    )

    def clear_status():
        status_label.configure(text="")
        status_label.pack_forget()

    def show_status(message):
        status_label.configure(text=message)
        status_label.pack(anchor="w", pady=(0, 8))

    def clear_conversion_result(*_):
        result_label.configure(text="Your converted value will appear here.")
        clear_status()

    category.trace_add("write", update_units)
    category.trace_add("write", clear_conversion_result)
    from_unit.trace_add("write", clear_conversion_result)
    to_unit.trace_add("write", clear_conversion_result)

    def convert():
        result_label.configure(text="Your converted value will appear here.")
        clear_status()
        try:
            value = float(value_entry.get().strip())
            if not math.isfinite(value):
                raise ValueError
        except ValueError:
            show_status("Enter a valid number to convert.")
            return

        selected_category = category.get()
        units = UNIT_CATEGORIES[selected_category]

        if selected_category == "Temperature":
            try:
                result = convert_temperature(
                    value,
                    from_unit.get(),
                    to_unit.get()
                )
            except ValueError as error:
                show_status(str(error))
                return
        else:
            result = value * units[from_unit.get()] / units[to_unit.get()]

        if not math.isfinite(result):
            show_status("The converted value is outside the supported range.")
            return

        result_label.configure(text=format(result, ".10g"))

    convert_button = tk.Button(
        card,
        text="Convert",
        command=convert,
        bg=ACCENT,
        fg=BACKGROUND,
        activebackground="#20D5A8",
        activeforeground=BACKGROUND,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 11, "bold"),
        padx=20,
        pady=10
    )
    add_hover_effect(convert_button)
    convert_button.pack(anchor="w")

    value_entry.focus_set()