import math
import statistics
import tkinter as tk
from collections import Counter

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"
ERROR = "#FF8A8A"


def _parse_values(text):
    tokens = text.replace(",", " ").split()
    if not tokens:
        raise ValueError("Enter at least one number.")

    try:
        values = [float(token) for token in tokens]
    except ValueError as error:
        raise ValueError(
            "Enter numbers separated by commas or spaces."
        ) from error

    if not all(math.isfinite(value) for value in values):
        raise ValueError("All values must be finite numbers.")
    return values


def _calculate_statistics(values):
    if not values:
        raise ValueError("Enter at least one number.")
    if not all(math.isfinite(value) for value in values):
        raise ValueError("All values must be finite numbers.")

    frequencies = Counter(values)
    highest_frequency = max(frequencies.values())
    if highest_frequency == 1:
        mode = "No mode"
    else:
        mode = ", ".join(
            "{:,.6g}".format(value)
            for value in sorted(
                value
                for value, frequency in frequencies.items()
                if frequency == highest_frequency
            )
        )

    try:
        mean = statistics.fmean(values)
        median = statistics.median(values)
        value_range = max(values) - min(values)
        variance = statistics.pvariance(values)
        standard_deviation = statistics.pstdev(values)
    except (OverflowError, statistics.StatisticsError) as error:
        raise ValueError(
            "The values are outside the supported numeric range."
        ) from error

    if not all(
        math.isfinite(value)
        for value in (mean, median, value_range, variance, standard_deviation)
    ):
        raise ValueError("The results are outside the supported numeric range.")

    return {
        "Mean": mean,
        "Median": median,
        "Mode": mode,
        "Range": value_range,
        "Population variance": variance,
        "Population standard deviation": standard_deviation,
    }


def show_statistics_calculator(content):
    """Render the statistics calculator in an existing Tkinter content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    card = tk.Frame(content, bg=CARD, padx=20, pady=16)
    card.pack(fill="both", expand=True, padx=20, pady=16)

    tk.Label(
        card,
        text="Statistics Calculator",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(anchor="w")
    tk.Label(
        card,
        text="Calculate mean, median, mode, range, variance, and standard deviation.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(4, 9))

    tk.Label(
        card,
        text="NUMBERS  (separate with commas or spaces)",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(0, 6))
    values_input = tk.Text(
        card,
        height=3,
        wrap="word",
        bg=INPUT_BACKGROUND,
        fg="white",
        insertbackground="white",
        relief="flat",
        font=("Segoe UI", 12),
        highlightthickness=1,
        highlightbackground="#343C50",
        highlightcolor=ACCENT
    )
    values_input.pack(fill="x")

    tk.Label(
        card,
        text="Example: 12, 15, 18, 18",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9)
    ).pack(anchor="w", pady=(5, 0))

    results_frame = tk.Frame(card, bg=BACKGROUND, padx=12, pady=8)
    results_frame.pack(fill="both", expand=True, pady=(8, 6))
    results_frame.grid_columnconfigure(0, weight=1, uniform="stat")
    results_frame.grid_columnconfigure(1, weight=1, uniform="stat")
    for row in range(3):
        results_frame.grid_rowconfigure(row, weight=1, uniform="stat_row")

    result_labels = {}
    metric_names = (
        "Mean",
        "Median",
        "Mode",
        "Range",
        "Population variance",
        "Population standard deviation",
    )
    for index, name in enumerate(metric_names):
        row, column = divmod(index, 2)
        metric = tk.Frame(results_frame, bg=BACKGROUND)
        metric.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=(0, 8) if column == 0 else (8, 0),
            pady=3
        )
        tk.Label(
            metric,
            text=name.upper(),
            bg=BACKGROUND,
            fg=MUTED_TEXT,
            font=("Segoe UI", 8, "bold"),
            anchor="w",
            justify="left",
            wraplength=260
        ).pack(anchor="w")
        result = tk.Label(
            metric,
            text="--",
            bg=BACKGROUND,
            fg=ACCENT,
            font=("Segoe UI", 13, "bold"),
            anchor="w",
            justify="left",
            wraplength=260
        )
        result.pack(anchor="w", pady=(3, 0))
        result_labels[name] = result

    status_label = tk.Label(
        card,
        text="",
        bg=CARD,
        fg=ERROR,
        font=("Segoe UI", 9)
    )

    def calculate():
        for result in result_labels.values():
            result.configure(text="--")
        status_label.pack_forget()

        try:
            values = _parse_values(values_input.get("1.0", "end-1c"))
            results = _calculate_statistics(values)
        except ValueError as error:
            status_label.configure(text=str(error))
            status_label.pack(anchor="w", pady=(4, 6), before=results_frame)
            return

        for name, result in results.items():
            if name == "Mode":
                formatted = result
            else:
                formatted = "{:,.6g}".format(result)
            result_labels[name].configure(text=formatted)

    calculate_button = tk.Button(
        card,
        text="Calculate Statistics",
        command=calculate,
        bg=ACCENT,
        fg=BACKGROUND,
        activebackground="#20D5A8",
        activeforeground=BACKGROUND,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=16,
        pady=8
    )
    add_hover_effect(calculate_button)
    calculate_button.pack(anchor="w", pady=(12, 0), before=results_frame)

    values_input.focus_set()
