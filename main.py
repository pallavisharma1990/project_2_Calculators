import math
import os
import sys
import tkinter as tk
from fractions import Fraction

from calculators.age_calculator import show_age_calculator
from calculators.bmi_calculator import show_bmi_calculator
from calculators.currency_converter import show_currency_converter
from calculators.finance_calculator import show_finance_calculator
from calculators.statistics_calculator import show_statistics_calculator
from calculators.unit_converter import show_unit_converter
from calculators.ui_helpers import add_hover_effect


root = tk.Tk()

root.title("7 in 1 Pro calculator")
root.geometry("1000x570")
root.minsize(760, 480)
root.configure(bg="#0B1740")


# ---------------------------
# MAIN AREA
# ---------------------------

main_frame = tk.Frame(
	root,
	bg="#0B1740"
)

main_frame.pack(fill="both", expand=True)

# ---------------------------
# SIDEBAR
# ---------------------------

sidebar = tk.Frame(
	main_frame,
	bg="#171D29",
	width=220
)

sidebar.pack(
	side="left",
	fill="y"
)

sidebar.pack_propagate(False)

# ---------------------------
# CONTENT AREA
# ---------------------------

content = tk.Frame(
	main_frame,
	bg="#0B1740"
)

content.pack(
	side="right",
	fill="both",
	expand=True
)

sidebar_buttons = {}
sidebar_indicators = {}
active_sidebar_item = None


def style_sidebar_button(item, hovered=False):
    button = sidebar_buttons.get(item)
    if button is None:
        return

    is_active = item == active_sidebar_item
    button.configure(
        bg=(
            "#303A47" if is_active
            else "#2A3441" if hovered
            else "#202936"
        ),
        fg="#43D1BC" if is_active or hovered else "#E5E9EF",
        font=("Segoe UI", 11, "bold" if is_active else "normal")
    )
    indicator = sidebar_indicators.get(item)
    if indicator is not None:
        indicator.configure(bg="#43D1BC" if is_active else "#171D29")


def show_page(name):
    global scientific_calculator_active, active_sidebar_item
    scientific_calculator_active = False
    active_sidebar_item = name if name in sidebar_buttons else None
    for button_name in sidebar_buttons:
        style_sidebar_button(button_name)

    if name in ("Welcome", "🏠 Dashboard"):
        for widget in content.winfo_children():
            widget.destroy()

        dashboard = tk.Canvas(
            content,
            bg="#0B1740",
            highlightthickness=0
        )
        dashboard.pack(fill="both", expand=True)

        tools = (
            (
                "Scientific Calculator",
                "Basic arithmetic plus sin, cos, tan, log, ln, square root, and square. Includes degree/radian modes, fraction or scientific display, memory, and calculation history.",
                "🧮 Scientific Calculator"
            ),
            (
                "Statistics Calculator",
                "Enter values separated by spaces or commas to calculate mean, median, mode, range, population variance, and standard deviation.",
                "📊 Statistics Calculator"
            ),
            (
                "Finance Calculator",
                "Calculate loan EMI, total interest and payment; simple or compound interest; and discount savings with the final price.",
                "💹 Finance Calculator"
            ),
            (
                "Currency Converter",
                "Convert between popular international currencies.",
                "💱 Currency Converter"
            ),
            (
                "Unit Converter",
                "Convert length, weight, temperature, speed, area, and volume between supported units.",
                "📏 Unit Converter"
            ),
            (
                "BMI & Daily Calories",
                "Find BMI and category from weight and height; estimate daily calories using age, gender, measurements, and activity level.",
                "⚖ BMI Calculator"
            ),
            (
                "Age & Date Difference",
                "Calculate age in years, months, and days, or compare two dates by years, months, weeks, days, and total days.",
                "📅 Age Calculator"
            )
        )

        def draw_dashboard(event):
            dashboard.delete("all")
            width = event.width
            height = event.height

            dashboard.create_text(
                28,
                18,
                text="7 in 1 Pro Calculator",
                fill="white",
                font=("Segoe UI", 18, "bold"),
                anchor="nw"
            )
            dashboard.create_text(
                28,
                49,
                text="Calculate  •  Analyse  •  Optimize  •  Convert",
                fill="#43D1BC",
                font=("Segoe UI", 10, "bold"),
                anchor="nw"
            )
            dashboard.create_text(
                28,
                72,
                text="AVAILABLE TOOLS",
                fill="white",
                font=("Segoe UI", 10, "bold"),
                anchor="nw"
            )

            y = 100
            text_width = max(280, width - 112)
            row_gap = max(
                8,
                min(22, (height - 150 - len(tools) * 46) // len(tools))
            )

            def draw_tool(index, title, description, page_name, x, top, item_width):
                tag = "tool-{}".format(index)
                title_id = dashboard.create_text(
                    x,
                    top,
                    text=title,
                    fill="white",
                    font=("Segoe UI", 10, "bold"),
                    anchor="nw",
                    tags=(tag, "tool")
                )
                title_bounds = dashboard.bbox(title_id)
                description_top = title_bounds[3] + 1
                description_id = dashboard.create_text(
                    x,
                    description_top,
                    text=description,
                    fill="#AAB2C5",
                    font=("Segoe UI", 9),
                    anchor="nw",
                    justify="left",
                    width=item_width,
                    tags=(tag, "tool")
                )
                description_bounds = dashboard.bbox(description_id)
                dashboard.tag_bind(
                    tag,
                    "<Button-1>",
                    lambda _event, target=page_name: show_page(target)
                )
                dashboard.tag_bind(
                    tag,
                    "<Enter>",
                    lambda _event: dashboard.configure(cursor="hand2")
                )
                dashboard.tag_bind(
                    tag,
                    "<Leave>",
                    lambda _event: dashboard.configure(cursor="")
                )
                return description_bounds[3]

            for index, (title, description, page_name) in enumerate(tools):
                y = draw_tool(
                    index,
                    title,
                    description,
                    page_name,
                    28,
                    y,
                    text_width
                ) + row_gap

            dashboard.create_text(
                width * 0.5,
                height - 18,
                text="Built with Python and Tkinter",
                fill="#7E889B",
                font=("Segoe UI", 9, "italic"),
                anchor="center",
                tags="dashboard-footer"
            )

        dashboard.bind("<Configure>", draw_dashboard)
    elif name == "🧮 Scientific Calculator":
        show_calculator()
    elif name == "📊 Statistics Calculator":
        show_statistics_calculator(content)
    elif name == "📅 Age Calculator":
        show_age_calculator(content)
    elif name == "⚖ BMI Calculator":
        show_bmi_calculator(content)
    elif name == "📏 Unit Converter":
        show_unit_converter(content)
    elif name == "💱 Currency Converter":
        show_currency_converter(content)
    elif name == "💹 Finance Calculator":
        show_finance_calculator(content)
    else:
        for widget in content.winfo_children():
            widget.destroy()

        tk.Label(
            content,
            text=name,
            bg="#0B1740",
            fg="white",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=(40, 20))

display_entry = None
display_expression_label = None
scientific_calculator_active = False
panel_window = None
panel_memory_label = None
panel_display_label = None
panel_history_label = None
calculator_state = {
    "current": "0",
    "expression": "",
    "stored": None,
    "operator": None,
    "reset_on_input": False,
    "angle_unit": "DEG",
    "scientific_notation": False,
    "fraction_display": False,
    "memory": 0.0,
    "history": [],
    "groups": []
}


def format_display_value(value):
    if value == "Error":
        return value

    number = float(value)
    if calculator_state["fraction_display"]:
        fraction = Fraction(number).limit_denominator(10000)
        if fraction.denominator == 1:
            return str(fraction.numerator)
        return "{}/{}".format(fraction.numerator, fraction.denominator)
    if calculator_state["scientific_notation"]:
        return format(number, ".6e")
    return value


def update_calculator_display(value):
    if value != "Error":
        try:
            number = float(value)
        except ValueError:
            number = None
        if number is not None and not math.isfinite(number):
            show_calculator_error()
            return

    calculator_state["current"] = value
    if display_entry is not None:
        display_entry.configure(state="normal")
        display_entry.delete(0, tk.END)
        display_entry.insert(0, format_display_value(value))
        display_entry.configure(state="readonly")
    refresh_auxiliary_panel()


def update_calculator_expression(expression):
    calculator_state["expression"] = expression
    if (
        display_expression_label is not None
        and display_expression_label.winfo_exists()
    ):
        display_expression_label.configure(text=expression)


def refresh_auxiliary_panel():
    if panel_window is None:
        return

    panel_memory_label.configure(
        text="Memory: " + format_calculator_result(calculator_state["memory"])
    )
    panel_display_label.configure(text="Display: " + calculator_state["current"])
    history = calculator_state["history"][-8:]
    panel_history_label.configure(
        text="Recent calculations:\n" + ("\n".join(reversed(history)) if history else "No calculations yet")
    )


def record_calculation(entry):
    calculator_state["history"].append(entry)
    refresh_auxiliary_panel()


def toggle_angle_unit(button):
    calculator_state["angle_unit"] = (
        "RAD" if calculator_state["angle_unit"] == "DEG" else "DEG"
    )
    button.configure(text=calculator_state["angle_unit"])


def toggle_scientific_notation(button):
    calculator_state["scientific_notation"] = not calculator_state["scientific_notation"]
    button.configure(
        relief="sunken" if calculator_state["scientific_notation"] else "flat"
    )
    update_calculator_display(calculator_state["current"])


def toggle_fraction_display(button):
    calculator_state["fraction_display"] = not calculator_state["fraction_display"]
    button.configure(text="DEC" if calculator_state["fraction_display"] else "a/b")
    update_calculator_display(calculator_state["current"])


def calculator_memory_action(action):
    current = calculator_state["current"]
    if action == "MC":
        calculator_state["memory"] = 0.0
    elif action == "MR":
        update_calculator_display(format_calculator_result(calculator_state["memory"]))
        calculator_state["reset_on_input"] = True
    elif current != "Error":
        value = float(current)
        if action == "MS":
            calculator_state["memory"] = value
        elif action in ("M+", "M-"):
            result = (
                calculator_state["memory"] + value
                if action == "M+"
                else calculator_state["memory"] - value
            )
            if not math.isfinite(result):
                show_calculator_error()
                return
            calculator_state["memory"] = result
    refresh_auxiliary_panel()


def show_function_picker():
    picker = tk.Toplevel(root)
    picker.title("Scientific functions")
    picker.configure(bg="#1E2330")
    picker.resizable(False, False)

    tk.Label(
        picker,
        text="Apply a function to the displayed value",
        bg="#1E2330",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(padx=12, pady=(12, 8))

    function_frame = tk.Frame(picker, bg="#1E2330")
    function_frame.pack(padx=8, pady=(0, 10))
    for index, key in enumerate(("sin", "cos", "tan", "log", "ln", "√", "x²")):
        function_button = tk.Button(
            function_frame,
            text=key,
            command=lambda selected=key: (
                enter_calculator_key(selected),
                picker.destroy()
            ),
            bg="#343C50",
            fg="white",
            activebackground="#343C50",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            width=6
        )
        add_hover_effect(function_button)
        function_button.grid(row=index // 4, column=index % 4, padx=3, pady=3)


def close_calculator_panel():
    global panel_window, panel_memory_label, panel_display_label, panel_history_label
    panel_window.destroy()
    panel_window = None
    panel_memory_label = None
    panel_display_label = None
    panel_history_label = None


def toggle_calculator_panel():
    global panel_window, panel_memory_label, panel_display_label, panel_history_label
    if panel_window is not None:
        close_calculator_panel()
        return

    panel_window = tk.Toplevel(root)
    panel_window.title("Calculator panel")
    panel_window.configure(bg="#1E2330")
    panel_window.protocol("WM_DELETE_WINDOW", close_calculator_panel)

    panel_memory_label = tk.Label(
        panel_window, bg="#1E2330", fg="white", anchor="w", font=("Segoe UI", 10)
    )
    panel_memory_label.pack(fill="x", padx=12, pady=(12, 6))
    panel_display_label = tk.Label(
        panel_window, bg="#1E2330", fg="white", anchor="w", font=("Segoe UI", 10)
    )
    panel_display_label.pack(fill="x", padx=12, pady=6)
    panel_history_label = tk.Label(
        panel_window, bg="#1E2330", fg="white", justify="left", anchor="nw",
        font=("Segoe UI", 10)
    )
    panel_history_label.pack(fill="both", expand=True, padx=12, pady=(6, 12))
    refresh_auxiliary_panel()


def format_calculator_result(value):
    if value == 0:
        return "0"
    return format(value, ".12g")


def clear_calculator():
    calculator_state["stored"] = None
    calculator_state["operator"] = None
    calculator_state["reset_on_input"] = False
    calculator_state["groups"].clear()
    update_calculator_expression("")
    update_calculator_display("0")


def show_calculator_error():
    calculator_state["stored"] = None
    calculator_state["operator"] = None
    calculator_state["reset_on_input"] = True
    calculator_state["groups"].clear()
    update_calculator_display("Error")


def enter_calculator_key(key):
    if key in ("C", "AC"):
        clear_calculator()
        return

    if key == "=":
        while calculator_state["groups"]:
            enter_calculator_key(")")

    current = calculator_state["current"]
    if current == "Error":
        clear_calculator()
        current = "0"

    if key.isdigit() or key == ".":
        was_reset = calculator_state["reset_on_input"]
        if calculator_state["reset_on_input"]:
            current = "0"
            calculator_state["reset_on_input"] = False

        if key == ".":
            if "." not in current:
                current = current + "." if current else "0."
        elif current == "0":
            current = key
        else:
            current += key
        try:
            if not math.isfinite(float(current)):
                show_calculator_error()
                return
        except ValueError:
            pass
        update_calculator_display(current)
        if (
            calculator_state["stored"] is not None
            and calculator_state["operator"] is not None
        ):
            update_calculator_expression(
                "{} {} {}".format(
                    format_calculator_result(calculator_state["stored"]),
                    calculator_state["operator"],
                    current
                )
            )
        elif calculator_state["groups"]:
            update_calculator_expression(
                calculator_state["expression"] + key
            )
        elif was_reset:
            update_calculator_expression("")
    elif key == "(":
        expression = calculator_state["expression"]
        calculator_state["groups"].append((
            calculator_state["stored"],
            calculator_state["operator"]
        ))
        calculator_state["stored"] = None
        calculator_state["operator"] = None
        calculator_state["reset_on_input"] = False
        update_calculator_expression(expression + "(")
        update_calculator_display("0")
    elif key == ")":
        if not calculator_state["groups"]:
            return

        expression = calculator_state["expression"] + ")"
        value = float(current)
        pending_operator = calculator_state["operator"]
        stored_value = calculator_state["stored"]
        if pending_operator and stored_value is not None:
            try:
                value = calculate_binary(stored_value, value, pending_operator)
            except (ZeroDivisionError, OverflowError):
                show_calculator_error()
                return
            record_calculation(
                "{} {} {} = {}".format(
                    format_calculator_result(stored_value),
                    pending_operator,
                    format_calculator_result(float(current)),
                    format_calculator_result(value)
                )
            )

        outer_stored, outer_operator = calculator_state["groups"].pop()
        if outer_operator and outer_stored is not None:
            try:
                value = calculate_binary(outer_stored, value, outer_operator)
            except (ZeroDivisionError, OverflowError):
                show_calculator_error()
                return

        calculator_state["stored"] = None
        calculator_state["operator"] = None
        calculator_state["reset_on_input"] = True
        if not calculator_state["groups"]:
            expression += " ="
        update_calculator_expression(expression)
        update_calculator_display(format_calculator_result(value))
    elif key in ("+", "−", "×", "÷"):
        value = float(current)
        pending_operator = calculator_state["operator"]
        stored_value = calculator_state["stored"]

        if pending_operator and stored_value is not None and not calculator_state["reset_on_input"]:
            previous_value = stored_value
            right_value = value
            try:
                value = calculate_binary(previous_value, right_value, pending_operator)
            except (ZeroDivisionError, OverflowError):
                show_calculator_error()
                return
            record_calculation(
                "{} {} {} = {}".format(
                    format_calculator_result(previous_value),
                    pending_operator,
                    format_calculator_result(right_value),
                    format_calculator_result(value)
                )
            )
            update_calculator_display(format_calculator_result(value))

        calculator_state["stored"] = value
        calculator_state["operator"] = key
        calculator_state["reset_on_input"] = True
        if calculator_state["groups"]:
            expression = calculator_state["expression"]
            if expression.rstrip().endswith(("+", "−", "×", "÷")):
                expression = expression.rsplit(" ", 1)[0]
            update_calculator_expression(expression + " " + key)
        else:
            update_calculator_expression(
                "{} {}".format(format_calculator_result(value), key)
            )
    elif key == "=":
        pending_operator = calculator_state["operator"]
        stored_value = calculator_state["stored"]
        if pending_operator and stored_value is not None:
            right_value = float(current)
            update_calculator_expression(
                "{} {} {} =".format(
                    format_calculator_result(stored_value),
                    pending_operator,
                    format_calculator_result(right_value)
                )
            )
            try:
                result = calculate_binary(stored_value, right_value, pending_operator)
            except (ZeroDivisionError, OverflowError):
                show_calculator_error()
            else:
                result_text = format_calculator_result(result)
                record_calculation(
                    "{} {} {} = {}".format(
                        format_calculator_result(stored_value),
                        pending_operator,
                        format_calculator_result(right_value),
                        result_text
                    )
                )
                update_calculator_display(result_text)
            calculator_state["stored"] = None
            calculator_state["operator"] = None
            calculator_state["reset_on_input"] = True
    elif key == "%":
        result = float(current) / 100
        if not math.isfinite(result):
            show_calculator_error()
            return
        update_calculator_display(format_calculator_result(result))
        if calculator_state["stored"] is not None:
            update_calculator_expression(
                "{} {} {}".format(
                    format_calculator_result(calculator_state["stored"]),
                    calculator_state["operator"],
                    calculator_state["current"]
                )
            )
        else:
            update_calculator_expression(current + "% =")
        calculator_state["reset_on_input"] = True
    elif key == "⌫":
        if not calculator_state["reset_on_input"]:
            shortened = current[:-1]
            update_calculator_display(shortened if shortened and shortened != "-" else "0")
            if calculator_state["stored"] is not None:
                update_calculator_expression(
                    "{} {} {}".format(
                        format_calculator_result(calculator_state["stored"]),
                        calculator_state["operator"],
                        calculator_state["current"]
                    )
                )
    elif key == "±":
        if current not in ("0", "Error"):
            result = -float(current)
            if not math.isfinite(result):
                show_calculator_error()
                return
            update_calculator_display(format_calculator_result(result))
            if calculator_state["stored"] is not None:
                update_calculator_expression(
                    "{} {} {}".format(
                        format_calculator_result(calculator_state["stored"]),
                        calculator_state["operator"],
                        calculator_state["current"]
                    )
                )
    elif key == "π":
        update_calculator_display(format_calculator_result(math.pi))
        update_calculator_expression("π")
        calculator_state["reset_on_input"] = True
    elif key in ("sin", "cos", "tan", "log", "ln", "√", "x²"):
        try:
            value = float(current)
            argument = (
                math.radians(value)
                if calculator_state["angle_unit"] == "DEG"
                else value
            )
            if key == "sin":
                result = math.sin(argument)
            elif key == "cos":
                result = math.cos(argument)
            elif key == "tan":
                result = math.tan(argument)
            elif key == "log":
                result = math.log10(value)
            elif key == "ln":
                result = math.log(value)
            elif key == "√":
                result = math.sqrt(value)
            else:
                result = value ** 2
            if not math.isfinite(result):
                raise OverflowError("The result is outside the supported range.")
        except (ValueError, OverflowError):
            show_calculator_error()
        else:
            result_text = format_calculator_result(result)
            update_calculator_expression(
                "{}({}) =".format(key, current)
            )
            record_calculation(
                "{}({}) = {}".format(key, current, result_text)
            )
            update_calculator_display(result_text)
        calculator_state["reset_on_input"] = True


def calculate_binary(left, right, operator):
    if operator == "+":
        result = left + right
    elif operator == "−":
        result = left - right
    elif operator == "×":
        result = left * right
    elif operator == "÷":
        result = left / right
    else:
        raise ValueError("Unsupported calculator operator: " + operator)

    if not math.isfinite(result):
        raise OverflowError("The result is outside the supported range.")
    return result


def create_calculator_page():
    global display_entry, display_expression_label
    for widget in content.winfo_children():
        widget.destroy()

    calculator_card = tk.Frame(
        content,
        bg="#1E2330",
        padx=16,
        pady=12
    )
    calculator_card.pack(expand=True)

    tk.Label(
        calculator_card,
        text="🧮 Scientific Calculator",
        bg="#1E2330",
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=(0, 8))

    display_frame = tk.Frame(
        calculator_card,
        bg="#0B1740",
        padx=12,
        pady=6
    )
    display_frame.pack(fill="x", pady=(0, 8))

    display_expression_label = tk.Label(
        display_frame,
        text=calculator_state["expression"],
        bg="#0B1740",
        fg="#8F98AA",
        anchor="e",
        font=("Segoe UI", 11)
    )
    display_expression_label.pack(fill="x")

    display_entry = tk.Entry(
        display_frame,
        justify="right",
        readonlybackground="#0B1740",
        bg="#0B1740",
        fg="white",
        relief="flat",
        state="readonly",
        font=("Segoe UI", 24, "bold")
    )
    display_entry.pack(fill="x")
    display_entry.configure(state="normal")
    display_entry.insert(0, format_display_value(calculator_state["current"]))
    display_entry.configure(state="readonly")

    return tk.Frame(calculator_card, bg="#1E2330")


def show_scientific_calculator():
    global scientific_calculator_active
    scientific_calculator_active = True
    keypad_frame = create_calculator_page()

    toolbar_frame = tk.Frame(keypad_frame.master, bg="#1E2330")
    toolbar_frame.pack(pady=(0, 2))

    toolbar_style = {
        "bg": "#343C50",
        "fg": "white",
        "activebackground": "#343C50",
        "activeforeground": "white",
        "relief": "flat",
        "cursor": "hand2",
        "font": ("Segoe UI", 12, "bold"),
        "width": 7,
        "height": 1,
        "takefocus": False
    }

    for column in range(7):
        toolbar_frame.grid_columnconfigure(
            column,
            weight=0 if column == 4 else 1,
            minsize=12 if column == 4 else 0
        )

    equals_style = dict(toolbar_style)
    equals_style.update({
        "bg": "#00D4FF",
        "activebackground": "#20D5A8"
    })
    equals_button = tk.Button(
        toolbar_frame,
        text="=",
        command=lambda: enter_calculator_key("="),
        **equals_style
    )
    add_hover_effect(equals_button)
    equals_button.grid(row=0, column=0, padx=3, pady=2, sticky="nsew")

    tk.Frame(
        toolbar_frame,
        bg="#343C50",
        width=1
    ).grid(row=0, column=4, sticky="ns", pady=2)

    memory_columns = (1, 2, 3, 5, 6)
    for action, column in zip(("MC", "MR", "M+", "M-", "MS"), memory_columns):
        memory_button = tk.Button(
            toolbar_frame,
            text=action,
            command=lambda selected=action: calculator_memory_action(selected),
            **toolbar_style
        )
        add_hover_effect(memory_button)
        memory_button.grid(row=0, column=column, padx=3, pady=2, sticky="nsew")

    keypad_frame.pack()

    for column in range(7):
        keypad_frame.grid_columnconfigure(
            column,
            weight=0 if column == 4 else 1,
            minsize=12 if column == 4 else 0
        )

    key_rows = [
        [("C", "#FF6B6B"), ("⌫", "#343C50"), ("√", "#343C50"), ("÷", "#343C50"), ("(", "#30394B"), (")", "#30394B")],
        [("7", "#262D3D"), ("8", "#262D3D"), ("9", "#262D3D"), ("×", "#343C50"), ("x²", "#30394B"), ("cos", "#30394B")],
        [("4", "#262D3D"), ("5", "#262D3D"), ("6", "#262D3D"), ("−", "#343C50"), ("sin", "#30394B"), ("tan", "#30394B")],
        [("1", "#262D3D"), ("2", "#262D3D"), ("3", "#262D3D"), ("+", "#343C50"), ("log", "#30394B"), ("ln", "#30394B")],
        [("±", "#262D3D"), ("0", "#262D3D"), (".", "#262D3D"), ("a/b", "#343C50"), ("π", "#30394B"), ("%", "#30394B")]
    ]

    tk.Frame(
        keypad_frame,
        bg="#343C50",
        width=1
    ).grid(row=0, column=4, rowspan=len(key_rows), sticky="ns", pady=4)

    for row, keys in enumerate(key_rows):
        for column, (text, color) in enumerate(keys):
            key_button = tk.Button(
                keypad_frame,
                text=text,
                command=lambda key=text: enter_calculator_key(key),
                width=7,
                height=1,
                bg=color,
                fg="white",
                activebackground=(
                    "#E85D5D" if text == "C"
                    else "#20D5A8" if text == "="
                    else "#343C50"
                ),
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                takefocus=False,
                font=("Segoe UI", 12, "bold")
            )
            if text == "a/b":
                key_button.configure(
                    text="DEC" if calculator_state["fraction_display"] else "a/b",
                    command=lambda button=key_button: toggle_fraction_display(button)
                )
            add_hover_effect(key_button)
            key_button.grid(
                row=row,
                column=column if column < 4 else column + 1,
                padx=3,
                pady=2,
                sticky="nsew"
            )
    display_entry.focus_force()


def show_calculator():
    show_scientific_calculator()


def _calculator_key_from_event(event):
    key = event.char
    character_keys = {
        "+": "+",
        "-": "−",
        "−": "−",
        "*": "×",
        "×": "×",
        "/": "÷",
        "÷": "÷",
        "=": "=",
        "(": "(",
        ")": ")",
        "%": "%",
        ".": ".",
        "⌫": "⌫",
        "±": "±",
        "π": "π",
        "c": "C",
        "C": "C",
    }
    if key.isdigit():
        return key
    if key in character_keys:
        return character_keys[key]

    keysym_keys = {
        "Return": "=",
        "KP_Enter": "=",
        "BackSpace": "⌫",
        "Delete": "C",
        "Escape": "C",
        "plus": "+",
        "minus": "−",
        "asterisk": "×",
        "slash": "÷",
        "KP_Add": "+",
        "KP_Subtract": "−",
        "KP_Multiply": "×",
        "KP_Divide": "÷",
        "KP_Decimal": ".",
        "parenleft": "(",
        "parenright": ")",
        "percent": "%",
        "equal": "=",
        "KP_Equal": "=",
        "KP_Separator": ".",
        "x": "×",
        "X": "×",
    }
    if event.keysym in keysym_keys:
        return keysym_keys[event.keysym]
    if event.keysym.isdigit():
        return event.keysym
    if event.keysym.startswith("KP_") and event.keysym[3:].isdigit():
        return event.keysym[3:]
    return None


def handle_scientific_key(event):
    if (
        not scientific_calculator_active
        or display_entry is None
        or not display_entry.winfo_exists()
    ):
        return None

    key = _calculator_key_from_event(event)
    if key is None:
        return None

    enter_calculator_key(key)
    return "break"


# ---------------------------
# MENU BUTTONS
# ---------------------------

buttons = [
	"🏠 Dashboard",
	"🧮 Scientific Calculator",
	"📊 Statistics Calculator",
	"💹 Finance Calculator",
	"💱 Currency Converter",
	"📏 Unit Converter",
	"⚖ BMI Calculator",
	"📅 Age Calculator"
]

sidebar_menu = tk.Frame(sidebar, bg="#171D29")
sidebar_menu.pack(side="top", fill="both", expand=True)

for item in buttons:
	row = tk.Frame(sidebar_menu, bg="#171D29")
	row.pack(fill="both", expand=True, padx=10, pady=3)
	indicator = tk.Frame(row, bg="#171D29", width=3)
	indicator.pack(side="left", fill="y")
	indicator.pack_propagate(False)
	button = tk.Button(
		row,
		text=item,
		command=lambda x=item: show_page(x),
		bg="#202936",
		fg="#E5E9EF",
		activebackground="#2A3441",
		activeforeground="#43D1BC",
		relief="flat",
		bd=0,
		highlightthickness=0,
		anchor="w",
		padx=14,
		font=("Segoe UI", 11),
		cursor="hand2"
	)
	button.pack(
		fill="both",
		expand=True,
	)
	sidebar_buttons[item] = button
	sidebar_indicators[item] = indicator
	button.bind(
		"<Enter>",
		lambda _event, selected=item: style_sidebar_button(selected, hovered=True)
	)
	button.bind(
		"<Leave>",
		lambda _event, selected=item: style_sidebar_button(selected)
	)

root.bind_all("<KeyPress>", handle_scientific_key, add="+")
show_page("🏠 Dashboard")

if "--screenshots" in sys.argv:
    from PIL import ImageGrab

    screenshots_dir = os.path.join(os.path.dirname(__file__), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    screenshot_pages = (
        ("dashboard", "🏠 Dashboard"),
        ("scientific-calculator", "🧮 Scientific Calculator"),
        ("statistics-calculator", "📊 Statistics Calculator"),
        ("finance-calculator", "💹 Finance Calculator"),
        ("currency-converter", "💱 Currency Converter"),
        ("unit-converter", "📏 Unit Converter"),
        ("bmi-calculator", "⚖ BMI Calculator"),
        ("age-calculator", "📅 Age Calculator"),
    )

    def capture_screenshots():
        root.update()
        bbox = (
            root.winfo_rootx(),
            root.winfo_rooty(),
            root.winfo_rootx() + root.winfo_width(),
            root.winfo_rooty() + root.winfo_height(),
        )

        for filename, page_name in screenshot_pages:
            show_page(page_name)
            root.update()
            root.after(100)
            root.update()
            ImageGrab.grab(bbox=bbox).save(
                os.path.join(screenshots_dir, "{}.png".format(filename))
            )

        root.destroy()

    root.after(500, capture_screenshots)

root.mainloop()



