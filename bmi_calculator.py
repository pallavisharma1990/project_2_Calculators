import math
import tkinter as tk

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"

ACTIVITY_MULTIPLIERS = {
    "Sedentary": 1.2,
    "Light": 1.375,
    "Moderate": 1.55,
    "Active": 1.725,
    "Very active": 1.9,
}


def _calculate_bmi(weight, height_cm):
    if not math.isfinite(weight) or not math.isfinite(height_cm):
        raise ValueError("Enter a valid positive number for weight and height.")
    if weight <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    height_m = height_cm / 100
    height_squared = height_m * height_m
    if not math.isfinite(height_squared) or height_squared == 0:
        raise ValueError("These measurements are outside the supported range.")

    bmi = weight / height_squared
    if not math.isfinite(bmi) or bmi <= 0:
        raise ValueError("These measurements are outside the supported range.")

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return bmi, category


def _calculate_daily_calories(age, gender, weight, height_cm, activity_level):
    if age < 18 or age > 120:
        raise ValueError("Age must be between 18 and 120 years.")
    if not math.isfinite(weight) or not math.isfinite(height_cm):
        raise ValueError("Enter valid positive numbers for weight and height.")
    if weight <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")
    if gender not in ("Male", "Female"):
        raise ValueError("Choose Male or Female for the calorie estimate.")
    if activity_level not in ACTIVITY_MULTIPLIERS:
        raise ValueError("Choose a valid activity level.")

    gender_adjustment = 5 if gender == "Male" else -161
    resting_calories = (
        10 * weight
        + 6.25 * height_cm
        - 5 * age
        + gender_adjustment
    )
    daily_calories = resting_calories * ACTIVITY_MULTIPLIERS[activity_level]
    if not math.isfinite(daily_calories) or daily_calories <= 0:
        raise ValueError("These details are outside the supported range.")
    return round(daily_calories)


def show_bmi_calculator(content):
    """Render the BMI calculator inside an existing Tkinter content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    card = tk.Frame(content, bg=CARD, padx=20, pady=8)
    card.pack(fill="both", expand=True, padx=14, pady=8)
    card.grid_columnconfigure(0, weight=1)

    tk.Label(
        card,
        text="BMI & Daily Calorie Calculator",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 20, "bold")
    ).pack(anchor="w")
    tk.Label(
        card,
        text="Enter your details to calculate BMI and estimated daily calories.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(2, 1))
    tk.Label(
        card,
        text="Daily calories are an estimate based on age, gender, measurements, and activity.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 8)
    ).pack(anchor="w", pady=(0, 4))

    inputs = tk.Frame(card, bg=CARD)
    inputs.pack(fill="x")
    inputs.grid_columnconfigure(0, weight=1, uniform="input")
    inputs.grid_columnconfigure(1, weight=1, uniform="input")

    def create_input(label_text, row, column):
        field = tk.Frame(inputs, bg=CARD)
        field.grid(
            row=row,
            column=column,
            sticky="ew",
            padx=(0, 10) if column == 0 else (10, 0),
            pady=(0, 4)
        )
        tk.Label(
            field,
            text=label_text,
            bg=CARD,
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 3))
        entry = tk.Entry(
            field,
            bg=INPUT_BACKGROUND,
            fg="white",
            insertbackground="white",
            relief="flat",
            font=("Segoe UI", 12),
            highlightthickness=1,
            highlightbackground="#343C50",
            highlightcolor=ACCENT
        )
        entry.pack(fill="x", ipady=3)
        return entry

    age_entry = create_input("Age (years, 18-120)", 0, 0)

    gender_field = tk.Frame(inputs, bg=CARD)
    gender_field.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=(0, 4))
    tk.Label(
        gender_field,
        text="Gender",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(0, 4))
    gender = tk.StringVar(master=content, value="Male")
    gender_options = tk.Frame(gender_field, bg=CARD)
    gender_options.pack(anchor="w", fill="x")
    for gender_option in ("Male", "Female"):
        gender_button = tk.Radiobutton(
            gender_options,
            text=gender_option,
            variable=gender,
            value=gender_option,
            bg=CARD,
            fg="white",
            selectcolor=INPUT_BACKGROUND,
            activebackground=CARD,
            activeforeground="white",
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        add_hover_effect(gender_button)
        gender_button.pack(side="left", padx=(0, 10))

    weight_entry = create_input("Weight (kg)", 1, 0)
    height_entry = create_input("Height (cm)", 1, 1)

    activity_field = tk.Frame(inputs, bg=CARD)
    activity_field.grid(
        row=2,
        column=0,
        columnspan=2,
        sticky="ew",
        pady=0
    )
    tk.Label(
        activity_field,
        text="Activity level",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(0, 4))
    activity_level = tk.StringVar(master=content, value="Moderate")
    activity_menu = tk.OptionMenu(
        activity_field,
        activity_level,
        *ACTIVITY_MULTIPLIERS.keys()
    )
    activity_menu.configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        highlightthickness=0,
        relief="flat",
        anchor="w",
        font=("Segoe UI", 10),
        padx=10,
        pady=3,
        cursor="hand2"
    )
    activity_menu["menu"].configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=ACCENT,
        activeforeground=BACKGROUND,
        relief="flat",
        font=("Segoe UI", 10)
    )
    add_hover_effect(activity_menu)
    activity_menu.pack(fill="x")

    results = tk.Frame(card, bg=BACKGROUND, padx=10, pady=5)
    results.pack(fill="x", pady=(8, 4))
    for column in range(3):
        results.grid_columnconfigure(column, weight=1, uniform="result")

    bmi_heading = tk.Label(
        results,
        text="BMI SCORE",
        bg=BACKGROUND,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9, "bold")
    )
    bmi_heading.grid(row=0, column=0, sticky="w")
    category_heading = tk.Label(
        results,
        text="CATEGORY",
        bg=BACKGROUND,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9, "bold")
    )
    category_heading.grid(row=0, column=1, sticky="w", padx=(8, 0))
    calorie_heading = tk.Label(
        results,
        text="DAILY CALORIES",
        bg=BACKGROUND,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9, "bold")
    )
    calorie_heading.grid(row=0, column=2, sticky="w", padx=(8, 0))

    score_label = tk.Label(
        results,
        text="--",
        bg=BACKGROUND,
        fg=ACCENT,
        font=("Segoe UI", 20, "bold")
    )
    score_label.grid(row=1, column=0, sticky="w", pady=(4, 0))
    category_label = tk.Label(
        results,
        text="--",
        bg=BACKGROUND,
        fg="white",
        font=("Segoe UI", 14, "bold")
    )
    category_label.grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(2, 0))
    calorie_label = tk.Label(
        results,
        text="--",
        bg=BACKGROUND,
        fg=ACCENT,
        font=("Segoe UI", 14, "bold")
    )
    calorie_label.grid(row=1, column=2, sticky="w", padx=(8, 0), pady=(2, 0))

    tk.Label(
        card,
        text=(
            "BMI scale (adults): Underweight <18.5  |  Normal 18.5-24.9  |  "
            "Overweight 25-29.9  |  Obese 30+"
        ),
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 8),
        anchor="w",
        justify="left",
        wraplength=600
    ).pack(anchor="w", fill="x", pady=(0, 4))

    status_label = tk.Label(
        card,
        text="",
        bg=CARD,
        fg="#FF8A8A",
        font=("Segoe UI", 8)
    )

    def show_status(message):
        status_label.configure(text=message)
        if not status_label.winfo_manager():
            status_label.pack(
                anchor="w",
                pady=(2, 4),
                before=calculate_button
            )

    def calculate_bmi():
        score_label.configure(text="--")
        category_label.configure(text="--")
        calorie_label.configure(text="--")
        status_label.pack_forget()
        try:
            age = int(age_entry.get().strip())
            weight = float(weight_entry.get().strip())
            height_cm = float(height_entry.get().strip())
        except ValueError:
            show_status("Enter a valid age in years, weight, and height.")
            return

        if age < 18 or age > 120:
            show_status("Age must be between 18 and 120 years.")
            return

        try:
            bmi, category = _calculate_bmi(weight, height_cm)
            daily_calories = _calculate_daily_calories(
                age,
                gender.get(),
                weight,
                height_cm,
                activity_level.get()
            )
        except ValueError as error:
            show_status(str(error))
            return

        score_label.configure(text="{:.1f}".format(bmi))
        category_label.configure(text=category)
        calorie_label.configure(text="{:,} kcal".format(daily_calories))

    def reset_calculator():
        for entry in (age_entry, weight_entry, height_entry):
            entry.delete(0, tk.END)
        gender.set("Male")
        activity_level.set("Moderate")
        score_label.configure(text="--")
        category_label.configure(text="--")
        calorie_label.configure(text="--")
        status_label.pack_forget()

    calculate_button = tk.Button(
        card,
        text="Calculate BMI & Calories",
        command=calculate_bmi,
        bg=ACCENT,
        fg=BACKGROUND,
        activebackground="#20D5A8",
        activeforeground=BACKGROUND,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=14,
        pady=6
    )
    add_hover_effect(calculate_button)
    calculate_button.pack(side="left", anchor="w")

    reset_button = tk.Button(
        card,
        text="Reset",
        command=reset_calculator,
        bg="#343C50",
        fg="white",
        activebackground="#4A566D",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=14,
        pady=6
    )
    add_hover_effect(reset_button)
    reset_button.pack(side="left", padx=(8, 0))

    weight_entry.focus_set()