import math
import tkinter as tk

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"
ERROR = "#FF8A8A"


def _validate_nonnegative(*values):
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Enter finite numeric values.")
    if any(value < 0 for value in values):
        raise ValueError("Values cannot be negative.")


def _check_results(*values):
    if not all(math.isfinite(value) for value in values):
        raise ValueError("The result is outside the supported numeric range.")
    return values


def _calculate_discount(amount, discount_percent):
    _validate_nonnegative(amount, discount_percent)
    if discount_percent > 100:
        raise ValueError("Discount cannot exceed 100%.")
    saved = amount * (discount_percent / 100)
    final_price = amount - saved
    return _check_results(saved, final_price)


def _calculate_simple_interest(principal, annual_rate, time_years):
    _validate_nonnegative(principal, annual_rate, time_years)
    interest = principal * (annual_rate / 100) * time_years
    total = principal + interest
    return _check_results(interest, total)


def _calculate_compound_interest(principal, annual_rate, time_years):
    _validate_nonnegative(principal, annual_rate, time_years)
    if principal == 0 or annual_rate == 0 or time_years == 0:
        return 0.0, principal

    try:
        growth = math.expm1(time_years * math.log1p(annual_rate / 100))
    except OverflowError as error:
        raise ValueError(
            "The result is outside the supported numeric range."
        ) from error
    interest = principal * growth
    total = principal + interest
    return _check_results(interest, total)


def _calculate_emi(loan_amount, annual_interest_rate, tenure_years):
    if not all(
        math.isfinite(value)
        for value in (loan_amount, annual_interest_rate, tenure_years)
    ):
        raise ValueError("Inputs must be finite numbers.")
    if loan_amount <= 0:
        raise ValueError("Loan amount must be greater than zero.")
    if annual_interest_rate < 0:
        raise ValueError("Interest rate cannot be negative.")
    if tenure_years <= 0:
        raise ValueError("Loan tenure must be greater than zero.")

    months_value = tenure_years * 12
    if not math.isfinite(months_value):
        raise ValueError("Loan tenure is outside the supported range.")
    tenure_months = round(months_value)
    if tenure_months < 1:
        raise ValueError("Loan tenure must be at least one month.")

    monthly_rate = annual_interest_rate / 1200
    try:
        if monthly_rate == 0:
            monthly_emi = loan_amount / tenure_months
        else:
            denominator = -math.expm1(
                -tenure_months * math.log1p(monthly_rate)
            )
            monthly_emi = loan_amount * monthly_rate / denominator
        total_payment = monthly_emi * tenure_months
    except (OverflowError, ZeroDivisionError) as error:
        raise ValueError(
            "The requested values are outside the supported range."
        ) from error

    total_interest = total_payment - loan_amount
    if not all(
        math.isfinite(value)
        for value in (monthly_emi, total_interest, total_payment)
    ):
        raise ValueError("The requested values are outside the supported range.")

    return monthly_emi, total_interest, total_payment, tenure_months


def show_finance_calculator(content):
    """Render all finance calculators inside an existing Tkinter content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    tk.Label(
        content,
        text="Finance Calculator",
        bg=BACKGROUND,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(anchor="w", padx=28, pady=(18, 2))
    tk.Label(
        content,
        text="Choose Loan EMI, Simple Interest, Compound Interest, or Discount, then enter values and calculate.",
        bg=BACKGROUND,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", padx=28, pady=(0, 8))

    card = tk.Frame(content, bg=CARD, padx=18, pady=16)
    card.pack(anchor="w", fill="x", padx=28, pady=(4, 14))

    tk.Label(
        card,
        text="Select Financial Tool",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9, "bold")
    ).pack(anchor="w", pady=(0, 4))

    selected_calculator = tk.StringVar(value="Loan EMI")
    calculator_menu = tk.OptionMenu(
        card,
        selected_calculator,
        "Loan EMI",
        "Simple Interest",
        "Compound Interest",
        "Discount"
    )
    calculator_menu.configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=INPUT_BACKGROUND,
        activeforeground="white",
        highlightthickness=0,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10),
        width=18
    )
    calculator_menu["menu"].configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=ACCENT,
        activeforeground=BACKGROUND,
        relief="flat"
    )
    add_hover_effect(calculator_menu)
    calculator_menu.pack(anchor="w", pady=(0, 12), ipady=3)

    fields_frame = tk.Frame(card, bg=CARD)
    fields_frame.pack(fill="x")

    results_panel = tk.Frame(card, bg=BACKGROUND, padx=8, pady=8)

    def show_result_message(message, color=ACCENT):
        for widget in results_panel.winfo_children():
            widget.destroy()
        tk.Label(
            results_panel,
            text=message,
            bg=BACKGROUND,
            fg=color,
            anchor="w",
            justify="left",
            font=("Segoe UI", 9, "bold")
        ).grid(row=0, column=0, columnspan=2, sticky="w")

    def show_result_cards(items):
        for widget in results_panel.winfo_children():
            widget.destroy()

        for column in range(2):
            results_panel.grid_columnconfigure(
                column,
                weight=1,
                uniform="finance_result"
            )

        for index, (label, value) in enumerate(items):
            row, column = divmod(index, 2)
            metric_card = tk.Frame(
                results_panel,
                bg=INPUT_BACKGROUND,
                padx=12,
                pady=9
            )
            metric_card.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=4,
                pady=4
            )
            tk.Label(
                metric_card,
                text=label.upper(),
                bg=INPUT_BACKGROUND,
                fg=MUTED_TEXT,
                anchor="w",
                font=("Segoe UI", 8, "bold")
            ).pack(anchor="w")
            tk.Label(
                metric_card,
                text=value,
                bg=INPUT_BACKGROUND,
                fg=ACCENT,
                anchor="w",
                font=("Segoe UI", 13, "bold")
            ).pack(anchor="w", pady=(3, 0))

    calculate_button = tk.Button(
        card,
        text="Calculate",
        bg=ACCENT,
        fg=BACKGROUND,
        activebackground="#20D5A8",
        activeforeground=BACKGROUND,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=12,
        pady=6
    )
    add_hover_effect(calculate_button)

    entries = {}
    active_calculator = {
        "name": "Simple Interest",
        "calculator": _calculate_simple_interest,
        "result_labels": ("Interest", "Total amount")
    }

    def calculate():
        try:
            values = {
                key: float(entry.get().strip())
                for key, entry in entries.items()
            }
        except ValueError:
            show_result_message("Enter valid numbers in all fields.", ERROR)
            return

        try:
            result = active_calculator["calculator"](**values)
        except ValueError as error:
            show_result_message(str(error), ERROR)
            return

        result_items = []
        for label, value in zip(active_calculator["result_labels"], result):
            formatted_value = (
                "{:,} months".format(value)
                if label == "Tenure"
                else "{:,.2f}".format(value)
            )
            result_items.append((label, formatted_value))
        show_result_cards(result_items)

    calculate_button.configure(command=calculate)

    def render_calculator(*_):
        for widget in fields_frame.winfo_children():
            widget.destroy()

        entries.clear()
        show_result_message("Result will appear here.")

        calculator_name = selected_calculator.get()
        if calculator_name == "Compound Interest":
            fields = (
                ("principal", "PRINCIPAL", "50000"),
                ("annual_rate", "RATE (% P.A.)", "8"),
                ("time_years", "TIME (YEARS)", "3"),
            )
            active_calculator["name"] = calculator_name
            active_calculator["calculator"] = _calculate_compound_interest
            active_calculator["result_labels"] = ("Interest", "Total amount")
        elif calculator_name == "Discount":
            fields = (
                ("amount", "AMOUNT", "1000"),
                ("discount_percent", "DISCOUNT (%)", "10"),
            )
            active_calculator["name"] = calculator_name
            active_calculator["calculator"] = _calculate_discount
            active_calculator["result_labels"] = ("Amount saved", "Final price")
        elif calculator_name == "Loan EMI":
            fields = (
                ("loan_amount", "LOAN AMOUNT", "500000"),
                ("annual_interest_rate", "INTEREST RATE (% P.A.)", "8"),
                ("tenure_years", "TENURE (YEARS)", "5"),
            )
            active_calculator["name"] = calculator_name
            active_calculator["calculator"] = _calculate_emi
            active_calculator["result_labels"] = (
                "Monthly EMI",
                "Total interest",
                "Total payment",
                "Tenure"
            )
        else:
            fields = (
                ("principal", "PRINCIPAL", "50000"),
                ("annual_rate", "RATE (% P.A.)", "8"),
                ("time_years", "TIME (YEARS)", "3"),
            )
            active_calculator["name"] = "Simple Interest"
            active_calculator["calculator"] = _calculate_simple_interest
            active_calculator["result_labels"] = ("Interest", "Total amount")

        fields_frame.grid_columnconfigure(0, weight=1, uniform="field")
        fields_frame.grid_columnconfigure(1, weight=1, uniform="field")

        for index, (key, label_text, default) in enumerate(fields):
            row = 0 if len(fields) == 2 else index // 2
            column = index if len(fields) == 2 else index % 2
            column_span = 1 if len(fields) == 2 else (2 if index == 2 else 1)

            field = tk.Frame(fields_frame, bg=CARD)
            field.grid(
                row=row,
                column=column,
                columnspan=column_span,
                sticky="ew",
                padx=(0, 6) if column == 0 else (6, 0),
                pady=(0, 8)
            )
            tk.Label(
                field,
                text=label_text,
                bg=CARD,
                fg=MUTED_TEXT,
                font=("Segoe UI", 8, "bold")
            ).pack(anchor="w", pady=(0, 3))
            entry = tk.Entry(
                field,
                width=10,
                bg=INPUT_BACKGROUND,
                fg="white",
                insertbackground="white",
                relief="flat",
                font=("Segoe UI", 10),
                highlightthickness=1,
                highlightbackground="#343C50",
                highlightcolor=ACCENT
            )
            entry.insert(0, default)
            entry.pack(fill="x", ipady=5)
            entries[key] = entry

    selected_calculator.trace_add("write", render_calculator)
    render_calculator()
    results_panel.pack(fill="x", pady=(2, 8))

    reset_button = tk.Button(
        card,
        text="Reset",
        command=render_calculator,
        bg="#343C50",
        fg="white",
        activebackground="#4A566D",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=12,
        pady=6
    )
    add_hover_effect(reset_button)
    calculate_button.pack(side="left", anchor="w")
    reset_button.pack(side="left", padx=(8, 0))