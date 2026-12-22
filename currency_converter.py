import math
import tkinter as tk

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"

CURRENCY_NAMES = {
    "INR": "Indian Rupee",
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "AED": "UAE Dirham",
    "SAR": "Saudi Riyal",
    "JPY": "Japanese Yen",
    "CNY": "Chinese Yuan",
    "KWD": "Kuwaiti Dinar",
    "SGD": "Singapore Dollar",
    "CAD": "Canadian Dollar",
    "AUD": "Australian Dollar",
    "HKD": "Hong Kong Dollar",
}

INR_PER_UNIT = {
    "INR": 1,
    "USD": 85,
    "EUR": 92,
    "GBP": 105,
    "AED": 22.75,
    "SAR": 22.67,
    "JPY": 0.56,
    "CNY": 11.65,
    "KWD": 277,
    "SGD": 66,
    "CAD": 61,
    "AUD": 55,
    "HKD": 10.86,
}

CURRENCY_CODES = tuple(CURRENCY_NAMES)



def show_currency_converter(content):
    """Render the fixed-rate currency converter in an existing content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    card = tk.Frame(content, bg=CARD, padx=24, pady=20)
    card.pack(fill="both", expand=True, padx=24, pady=18)

    tk.Label(
        card,
        text="Currency Converter",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(anchor="w")
    tk.Label(
        card,
        text="Convert between popular international currencies.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(4, 8))
    tk.Label(
        card,
        text="Fixed indicative rates in INR",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9)
    ).pack(anchor="w", pady=(0, 14))

    amount_label = tk.Label(
        card,
        text="AMOUNT",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    )
    amount_label.pack(anchor="w", pady=(0, 7))
    amount_entry = tk.Entry(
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
    amount_placeholder = "Enter amount"
    amount_entry.insert(0, amount_placeholder)
    amount_entry.configure(fg=MUTED_TEXT)
    amount_entry.pack(fill="x", ipady=6)

    def clear_amount_placeholder(_event):
        if amount_entry.get() == amount_placeholder:
            amount_entry.delete(0, tk.END)
            amount_entry.configure(fg="white")

    def restore_amount_placeholder(_event):
        if not amount_entry.get().strip():
            amount_entry.insert(0, amount_placeholder)
            amount_entry.configure(fg=MUTED_TEXT)

    amount_entry.bind("<FocusIn>", clear_amount_placeholder)
    amount_entry.bind("<FocusOut>", restore_amount_placeholder)

    currency_display = {
        "{} - {}".format(code, CURRENCY_NAMES[code]): code
        for code in CURRENCY_CODES
    }
    currencies = tuple(currency_display)
    from_currency = tk.StringVar(
        master=content,
        value="INR - Indian Rupee"
    )
    to_currency = tk.StringVar(
        master=content,
        value="USD - US Dollar"
    )

    currency_fields = tk.Frame(card, bg=CARD)
    currency_fields.pack(fill="x", pady=(12, 0))
    currency_fields.grid_columnconfigure(0, weight=1, uniform="currency")
    currency_fields.grid_columnconfigure(1, weight=0)
    currency_fields.grid_columnconfigure(2, weight=1, uniform="currency")

    def create_currency_dropdown(label_text, variable, column):
        field = tk.Frame(currency_fields, bg=CARD)
        field.grid(
            row=0,
            column=column,
            sticky="ew",
            padx=(0, 10) if column == 0 else (10, 0)
        )
        tk.Label(
            field,
            text=label_text,
            bg=CARD,
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 7))
        menu_button = tk.OptionMenu(field, variable, *currencies)
        menu_button.configure(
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
        menu_button["menu"].configure(
            bg=INPUT_BACKGROUND,
            fg="white",
            activebackground=ACCENT,
            activeforeground=BACKGROUND,
            relief="flat",
            font=("Segoe UI", 10)
        )
        add_hover_effect(menu_button)
        menu_button.pack(fill="x")

    def swap_currencies():
        source = from_currency.get()
        from_currency.set(to_currency.get())
        to_currency.set(source)

    create_currency_dropdown("FROM CURRENCY", from_currency, 0)
    swap_button = tk.Button(
        currency_fields,
        text="⇄",
        command=swap_currencies,
        bg="#343C50",
        fg="white",
        activebackground="#4A566D",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 16, "bold"),
        width=3
    )
    add_hover_effect(swap_button)
    swap_button.grid(row=0, column=1, sticky="s", padx=6, pady=(0, 3))
    create_currency_dropdown("TO CURRENCY", to_currency, 2)

    result_placeholder = "Converted Amount\n--"
    result_label = tk.Label(
        card,
        text=result_placeholder,
        bg=BACKGROUND,
        fg=ACCENT,
        anchor="w",
        justify="left",
        padx=16,
        pady=10,
        font=("Segoe UI", 15, "bold")
    )
    result_label.pack(fill="x", pady=(16, 12))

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
        result_label.configure(text=result_placeholder)
        clear_status()

    from_currency.trace_add("write", clear_conversion_result)
    to_currency.trace_add("write", clear_conversion_result)

    def convert():
        result_label.configure(text=result_placeholder)
        clear_status()
        try:
            amount_text = amount_entry.get().strip()
            if amount_text == amount_placeholder:
                raise ValueError
            amount = float(amount_text)
            if not math.isfinite(amount):
                raise ValueError
        except ValueError:
            show_status("Enter a valid amount to convert.")
            return

        source = currency_display[from_currency.get()]
        target = currency_display[to_currency.get()]
        rate = INR_PER_UNIT[source] / INR_PER_UNIT[target]
        converted_amount = amount * rate
        if not math.isfinite(converted_amount):
            show_status("The converted amount is outside the supported range.")
            return

        result_label.configure(
            text="Converted Amount\n{:,.2f} {}".format(converted_amount, target)
        )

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
