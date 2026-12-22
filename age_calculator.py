import calendar
import tkinter as tk
from datetime import date

from calculators.ui_helpers import add_hover_effect


BACKGROUND = "#0B1740"
CARD = "#1E2330"
ACCENT = "#00D4FF"
MUTED_TEXT = "#AAB2C5"
INPUT_BACKGROUND = "#262D3D"


def _show_date_picker(parent, anchor_widget, initial_date, on_select):
    popup = tk.Toplevel(parent)
    popup.title("Select date")
    popup.configure(bg=CARD)
    popup.resizable(False, False)
    popup.transient(parent.winfo_toplevel())

    view = {
        "year": initial_date.year,
        "month": initial_date.month,
        "show_years": False
    }
    month_value = tk.StringVar(
        master=popup,
        value=calendar.month_name[initial_date.month]
    )
    month_names = tuple(calendar.month_name[1:])
    calendar_frame = tk.Frame(popup, bg=CARD, padx=12)
    calendar_frame.pack(fill="both", expand=True)
    for column in range(7):
        calendar_frame.grid_columnconfigure(column, weight=1)

    def render_month():
        for widget in calendar_frame.winfo_children():
            widget.destroy()

        for column, weekday in enumerate(("Su", "Mo", "Tu", "We", "Th", "Fr", "Sa")):
            tk.Label(
                calendar_frame,
                text=weekday,
                bg=CARD,
                fg=MUTED_TEXT,
                font=("Segoe UI", 9, "bold"),
                width=4
            ).grid(row=0, column=column, pady=(0, 5))

        weeks = calendar.Calendar(firstweekday=6).monthdayscalendar(
            view["year"],
            view["month"]
        )
        for row in range(6):
            week = weeks[row] if row < len(weeks) else (0,) * 7
            for column, day in enumerate(week):
                if day == 0:
                    tk.Label(
                        calendar_frame,
                        text="",
                        bg=CARD,
                        width=4,
                        height=2
                    ).grid(row=row + 1, column=column, padx=1, pady=1)
                    continue

                is_selected = (
                    initial_date.year == view["year"]
                    and initial_date.month == view["month"]
                    and initial_date.day == day
                )
                is_today = (
                    date.today().year == view["year"]
                    and date.today().month == view["month"]
                    and date.today().day == day
                )
                day_button = tk.Button(
                    calendar_frame,
                    text=str(day),
                    command=lambda selected_day=day: choose_day(selected_day),
                    bg=ACCENT if is_selected else INPUT_BACKGROUND,
                    fg=BACKGROUND if is_selected else ACCENT if is_today else "white",
                    activebackground="#20D5A8",
                    activeforeground=BACKGROUND,
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    font=("Segoe UI", 10),
                    width=4,
                    height=2
                )
                day_button.grid(
                    row=row + 1,
                    column=column,
                    padx=1,
                    pady=1,
                    sticky="nsew"
                )

    def change_month(amount):
        if view["show_years"]:
            first_year = min(
                9989,
                ((view["year"] - 1) // 12) * 12 + 1
            )
            first_year = min(9989, max(1, first_year + amount * 12))
            view["year"] = min(first_year + 6, 9999)
            render_years()
            return

        month_index = view["month"] - 1 + amount
        year = view["year"] + month_index // 12
        if year < 1 or year > 9999:
            return
        view["year"] = year
        view["month"] = month_index % 12 + 1
        month_value.set(calendar.month_name[view["month"]])
        year_button.configure(text=str(year))
        render_month()

    def select_month(value):
        view["month"] = month_names.index(value) + 1
        view["show_years"] = False
        render_month()

    def select_year(year):
        view["year"] = year
        view["show_years"] = False
        year_button.configure(text=str(year))
        render_month()

    def render_years():
        view["show_years"] = True
        for widget in calendar_frame.winfo_children():
            widget.destroy()

        first_year = min(
            9989,
            ((view["year"] - 1) // 12) * 12 + 1
        )
        last_year = min(first_year + 11, 9999)
        tk.Label(
            calendar_frame,
            text="{} - {}".format(first_year, last_year),
            bg=CARD,
            fg=MUTED_TEXT,
            font=("Segoe UI", 9, "bold")
        ).grid(row=0, column=0, columnspan=4, pady=(0, 6))

        for index, year in enumerate(range(first_year, last_year + 1)):
            year_option = tk.Button(
                calendar_frame,
                text=str(year),
                command=lambda selected_year=year: select_year(selected_year),
                bg=ACCENT if year == view["year"] else INPUT_BACKGROUND,
                fg=BACKGROUND if year == view["year"] else "white",
                activebackground="#20D5A8",
                activeforeground=BACKGROUND,
                relief="flat",
                bd=0,
                cursor="hand2",
                font=("Segoe UI", 10),
                width=7,
                height=2
            )
            year_option.grid(
                row=1 + index // 4,
                column=index % 4,
                padx=2,
                pady=2,
                sticky="nsew"
            )

    def choose_day(day):
        on_select(date(view["year"], view["month"], day))
        popup.destroy()

    def choose_specific_date(value):
        on_select(value)
        popup.destroy()

    header = tk.Frame(popup, bg=CARD, padx=12, pady=10)
    header.pack(fill="x")
    header.grid_columnconfigure(1, weight=1)

    tk.Button(
        header,
        text="‹",
        command=lambda: change_month(-1),
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 14, "bold"),
        width=3
    ).grid(row=0, column=0, padx=(0, 8))

    month_menu = tk.OptionMenu(
        header,
        month_value,
        *month_names,
        command=select_month
    )
    month_menu.configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        highlightthickness=0,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10),
        width=9
    )
    month_menu["menu"].configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=ACCENT,
        activeforeground=BACKGROUND,
        relief="flat"
    )
    month_menu.grid(row=0, column=1, sticky="ew", padx=(0, 6))

    year_button = tk.Button(
        header,
        text=str(initial_date.year),
        command=render_years,
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 10),
        padx=8,
        pady=6
    )
    year_button.grid(row=0, column=2, padx=(0, 6))
    tk.Button(
        header,
        text="›",
        command=lambda: change_month(1),
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 14, "bold"),
        width=3
    ).grid(row=0, column=3, padx=(2, 0))

    footer = tk.Frame(popup, bg=CARD, padx=12, pady=10)
    footer.pack(fill="x")

    tk.Button(
        footer,
        text="Today",
        command=lambda: choose_specific_date(date.today()),
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground="#343C50",
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=12,
        pady=6
    ).pack(side="left")
    tk.Button(
        footer,
        text="Cancel",
        command=popup.destroy,
        bg=CARD,
        fg=MUTED_TEXT,
        activebackground=CARD,
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=12,
        pady=6
    ).pack(side="right")

    render_month()
    popup.update_idletasks()
    x = anchor_widget.winfo_rootx()
    y = anchor_widget.winfo_rooty() + anchor_widget.winfo_height()
    popup_width = popup.winfo_reqwidth()
    popup_height = popup.winfo_reqheight()
    if x + popup_width > popup.winfo_screenwidth():
        x = popup.winfo_screenwidth() - popup_width - 8
    if y + popup_height > popup.winfo_screenheight():
        y = anchor_widget.winfo_rooty() - popup_height
    popup.geometry("+{}+{}".format(max(0, x), max(0, y)))
    popup.grab_set()
    popup.focus_set()


def _add_months(value, months):
    month_index = value.month - 1 + months
    year = value.year + month_index // 12
    month = month_index % 12 + 1
    day = min(value.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def _calculate_age(birth_date, current_date):
    if birth_date > current_date:
        raise ValueError("Birth date cannot be in the future.")

    years = current_date.year - birth_date.year
    anniversary = _add_months(birth_date, years * 12)
    if anniversary > current_date:
        years -= 1
        anniversary = _add_months(birth_date, years * 12)

    months = (
        (current_date.year - anniversary.year) * 12
        + current_date.month - anniversary.month
    )
    month_anniversary = _add_months(anniversary, months)
    if month_anniversary > current_date:
        months -= 1
        month_anniversary = _add_months(anniversary, months)

    days = (current_date - month_anniversary).days
    return years, months, days


def _calculate_date_difference(start_date, end_date):
    if end_date < start_date:
        start_date, end_date = end_date, start_date

    total_days = (end_date - start_date).days
    years = end_date.year - start_date.year
    year_anniversary = _add_months(start_date, years * 12)
    if year_anniversary > end_date:
        years -= 1
        year_anniversary = _add_months(start_date, years * 12)

    months = (
        (end_date.year - year_anniversary.year) * 12
        + end_date.month - year_anniversary.month
    )
    month_anniversary = _add_months(year_anniversary, months)
    if month_anniversary > end_date:
        months -= 1
        month_anniversary = _add_months(year_anniversary, months)

    weeks, days = divmod((end_date - month_anniversary).days, 7)
    return years, months, weeks, days, total_days


def show_age_calculator(content):
    """Render the age calculator inside an existing Tkinter content frame."""
    for widget in content.winfo_children():
        widget.destroy()

    content.configure(bg=BACKGROUND)

    card = tk.Frame(content, bg=CARD, padx=28, pady=26)
    card.pack(fill="both", expand=True, padx=30, pady=30)

    tk.Label(
        card,
        text="Age Calculator",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(anchor="w")
    tk.Label(
        card,
        text="Calculate your age or the difference between two dates.",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(4, 16))

    tk.Label(
        card,
        text="CALCULATION TYPE",
        bg=CARD,
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(0, 7))

    calculation_mode = tk.StringVar(master=content, value="Calculate age")
    mode_menu = tk.OptionMenu(
        card,
        calculation_mode,
        "Calculate age",
        "Difference between dates"
    )
    mode_menu.configure(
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
    mode_menu["menu"].configure(
        bg=INPUT_BACKGROUND,
        fg="white",
        activebackground=ACCENT,
        activeforeground=BACKGROUND,
        relief="flat",
        font=("Segoe UI", 10)
    )
    add_hover_effect(mode_menu)
    mode_menu.pack(fill="x")

    date_fields = tk.Frame(card, bg=CARD)
    date_fields.pack(fill="x", pady=(16, 0))
    date_fields.grid_columnconfigure(0, weight=1, uniform="date")
    date_fields.grid_columnconfigure(1, weight=1, uniform="date")
    date_entries = {}
    date_labels = {}

    result_frame = tk.Frame(card, bg=BACKGROUND, padx=12, pady=16)
    result_frame.pack(fill="x", pady=(20, 16))
    for column in range(4):
        result_frame.grid_columnconfigure(column, weight=1, uniform="age")

    result_metrics = []
    for column, unit in enumerate(("YEARS", "MONTHS", "WEEKS", "DAYS")):
        metric = tk.Frame(result_frame, bg=BACKGROUND)
        metric.grid(row=0, column=column, sticky="ew", padx=6)
        value_label = tk.Label(
            metric,
            text="--",
            bg=BACKGROUND,
            fg=ACCENT,
            font=("Segoe UI", 24, "bold")
        )
        value_label.pack()
        unit_label = tk.Label(
            metric,
            text=unit,
            bg=BACKGROUND,
            fg=MUTED_TEXT,
            font=("Segoe UI", 9, "bold")
        )
        unit_label.pack(pady=(2, 0))
        result_metrics.append((metric, value_label, unit_label))

    difference_total_label = tk.Label(
        card,
        text="",
        bg=CARD,
        fg=MUTED_TEXT,
        font=("Segoe UI", 9)
    )

    status_label = tk.Label(
        card,
        text="",
        bg=CARD,
        fg="#FF8A8A",
        font=("Segoe UI", 10)
    )
    status_label.pack(anchor="w", pady=(0, 8))

    def selected_date(field_name):
        value = date_entries.get(field_name)
        if value is None:
            raise ValueError("Select a date for {}.".format(field_name.lower()))
        return value

    def calculate():
        for _, value_label, _ in result_metrics:
            value_label.configure(text="--")
        status_label.configure(text="", fg="#FF8A8A")
        difference_total_label.configure(text="")

        try:
            if calculation_mode.get() == "Difference between dates":
                start_date = selected_date("From")
                end_date = selected_date("To")
                years, months, weeks, days, total_days = _calculate_date_difference(
                    start_date,
                    end_date
                )
                for (_, value_label, _), value in zip(
                    result_metrics,
                    (years, months, weeks, days)
                ):
                    value_label.configure(text=str(value))
                difference_total_label.configure(
                    text="{} days in total".format(total_days)
                )
                return

            birth_date = selected_date("Date of birth")
        except ValueError as error:
            status_label.configure(text=str(error))
            return

        current_date = date.today()
        if birth_date > current_date:
            status_label.configure(text="Date of birth cannot be in the future.")
            return

        years, months, days = _calculate_age(birth_date, current_date)
        total_days = (current_date - birth_date).days
        for index, value in (
            (0, years),
            (1, months),
            (3, days),
            (2, total_days)
        ):
            value_label = result_metrics[index][1]
            value_label.configure(text=str(value))
        status_label.configure(
            text="Age as of " + current_date.strftime("%d %B %Y"),
            fg=ACCENT
        )

    calculate_button = tk.Button(
        card,
        text="Calculate",
        command=calculate,
        bg=ACCENT,
        fg=BACKGROUND,
        activebackground="#20D5A8",
        activeforeground=BACKGROUND,
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=18,
        pady=9
    )
    add_hover_effect(calculate_button)
    calculate_button.pack(anchor="w")

    def open_date_picker(field_name, anchor_widget):
        initial_date = date_entries[field_name] or date.today()

        def set_selected_date(value):
            date_entries[field_name] = value
            date_labels[field_name].configure(
                text=value.strftime("%B %d, %Y")
            )
            for _, value_label, _ in result_metrics:
                value_label.configure(text="--")
            difference_total_label.configure(text="")
            status_label.configure(text="", fg="#FF8A8A")

        _show_date_picker(
            content.winfo_toplevel(),
            anchor_widget,
            initial_date,
            set_selected_date
        )

    def render_mode(*_):
        for widget in date_fields.winfo_children():
            widget.destroy()
        date_entries.clear()
        date_labels.clear()
        difference_total_label.pack_forget()
        for column, (metric, value_label, unit_label) in enumerate(result_metrics):
            metric.grid(row=0, column=column, sticky="ew", padx=6)
            value_label.configure(text="--")
        for unit_label, unit in zip(
            (metric[2] for metric in result_metrics),
            ("YEARS", "MONTHS", "WEEKS", "DAYS")
        ):
            unit_label.configure(text=unit)
        status_label.configure(text="")

        if calculation_mode.get() == "Difference between dates":
            fields = ("From", "To")
            difference_total_label.pack(
                anchor="w",
                pady=(0, 12),
                before=status_label
            )
            calculate_button.configure(text="Calculate Difference")
        else:
            fields = ("Date of birth",)
            result_metrics[2][2].configure(text="TOTAL DAYS")
            result_metrics[3][2].configure(text="DAYS")
            result_metrics[3][0].grid(
                row=0,
                column=2,
                sticky="ew",
                padx=6
            )
            result_metrics[2][0].grid(
                row=0,
                column=3,
                sticky="ew",
                padx=6
            )
            calculate_button.configure(text="Calculate Age")

        today = date.today()
        for index, key in enumerate(fields):
            field = tk.Frame(date_fields, bg=CARD)
            field.grid(
                row=0,
                column=index,
                columnspan=2 if len(fields) == 1 else 1,
                sticky="ew",
                padx=(0, 10) if index == 0 else (10, 0)
            )
            tk.Label(
                field,
                text=key.upper(),
                bg=CARD,
                fg="white",
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w", pady=(0, 7))

            selected = today if key in ("From", "To") else None
            date_entries[key] = selected
            date_control = tk.Frame(field, bg=INPUT_BACKGROUND)
            date_control.pack(fill="x")
            date_label = tk.Label(
                date_control,
                text=(
                    selected.strftime("%B %d, %Y")
                    if selected
                    else "Select a date"
                ),
                bg=INPUT_BACKGROUND,
                fg="white",
                anchor="w",
                padx=12,
                pady=9,
                font=("Segoe UI", 11)
            )
            date_label.pack(side="left", fill="x", expand=True)
            date_labels[key] = date_label

            calendar_button = tk.Button(
                date_control,
                text="▦",
                bg=INPUT_BACKGROUND,
                fg=ACCENT,
                activebackground="#343C50",
                activeforeground="white",
                relief="flat",
                bd=0,
                cursor="hand2",
                font=("Segoe UI", 14, "bold"),
                padx=12,
                pady=4
            )
            calendar_button.configure(
                command=lambda field_name=key, anchor_widget=calendar_button:
                open_date_picker(field_name, anchor_widget)
            )
            calendar_button.pack(side="right")
            date_label.configure(cursor="hand2")
            date_label.bind(
                "<Button-1>",
                lambda _event, field_name=key, anchor_widget=calendar_button:
                open_date_picker(
                    field_name,
                    anchor_widget
                )
            )

    calculation_mode.trace_add("write", render_mode)
    render_mode()