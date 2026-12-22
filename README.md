# 7 in 1 Pro Calculator

7 in 1 Pro Calculator is a desktop calculator application built with Python and Tkinter. It provides a scientific calculator and six additional utility calculators through a single sidebar-based interface.

## Features

- **Dashboard** - Central welcome screen
- **Scientific Calculator** - Arithmetic, fractions, trigonometry, logarithms, square roots, powers, memory operations, and angle-unit controls
- **Statistics Calculator** - Mean, median, mode, range, population variance, and population standard deviation
- **Finance Calculator** - Loan EMI, simple interest, compound interest, and discount calculations
- **Currency Converter** - Converts using fixed indicative exchange rates
- **Unit Converter** - Length, weight, temperature, speed, area, and volume conversions
- **BMI Calculator** - BMI category and estimated daily calorie calculations
- **Age Calculator** - Age calculations and date-difference calculations

## Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

| Scientific Calculator | Statistics Calculator |
|---|---|
| ![Scientific Calculator](screenshots/scientific-calculator.png) | ![Statistics Calculator](screenshots/statistics-calculator.png) |

| Finance Calculator | Currency Converter |
|---|---|
| ![Finance Calculator](screenshots/finance-calculator.png) | ![Currency Converter](screenshots/currency-converter.png) |

| Unit Converter | BMI & Daily Calories |
|---|---|
| ![Unit Converter](screenshots/unit-converter.png) | ![BMI Calculator](screenshots/bmi-calculator.png) |

### Age & Date Difference

![Age Calculator](screenshots/age-calculator.png)

To regenerate all screenshots:

```powershell
python main.py --screenshots
```

## Requirements

- Python 3.10 or newer
- Tkinter
- Pillow (only for regenerating screenshots)

Tkinter is normally included with standard Python installations. Pillow is included in `requirements.txt` for the screenshot export mode.

## Installation

Clone or download the project, open a terminal in the project directory, and run:

```powershell
python -m pip install -r requirements.txt
```

On Linux, Tkinter may need to be installed separately through your system package manager.

## Running the Application

```powershell
python main.py
```

The application window opens with a dashboard where a calculator can be selected from the left sidebar.

## Compile and Verification Details

The project does not need a separate build step to run. You can compile all Python source files before starting the application to verify that the entry point and every calculator module are valid:

```powershell
python -m compileall -q main.py calculators
```

To compile individual calculator files on Windows PowerShell:

```powershell
python -m py_compile main.py calculators\age_calculator.py calculators\bmi_calculator.py calculators\calculator.py calculators\currency_converter.py calculators\finance_calculator.py calculators\statistics_calculator.py calculators\ui_helpers.py calculators\unit_converter.py
```

Compilation creates cached `.pyc` files in `__pycache__` directories. It does not execute the application or open the Tkinter window.

### Calculator Source Map

| Calculator | Python source |
|---|---|
| Scientific Calculator | `main.py` and `calculators/calculator.py` |
| Statistics Calculator | `calculators/statistics_calculator.py` |
| Finance Calculator | `calculators/finance_calculator.py` |
| Currency Converter | `calculators/currency_converter.py` |
| Unit Converter | `calculators/unit_converter.py` |
| BMI and Daily Calories | `calculators/bmi_calculator.py` |
| Age and Date Difference | `calculators/age_calculator.py` |

Each calculator is loaded by `main.py` and uses the shared Tkinter styling helper in `calculators/ui_helpers.py`.

### Create a Standalone Executable (Optional)

For an optional Windows standalone executable, install PyInstaller and build `main.py`:

```powershell
python -m pip install pyinstaller
python -m PyInstaller --noconsole --onefile --name "7-in-1-Pro-Calculator" main.py
```

The executable is written to the `dist` directory. PyInstaller is a build-only tool and is not required to compile or run the source application.

## Scientific Calculator Controls

The scientific calculator supports the keypad and keyboard input. It includes:

- Basic arithmetic: `+`, `-`, `*`, `/`
- Trigonometric functions: sine, cosine, and tangent
- `log`, natural logarithm, square root, and square
- Fraction and scientific notation display options
- Degree/radian angle modes
- Memory add, subtract, recall, and clear operations
- Calculation history

## Currency Exchange Rates

The currency converter works offline with fixed indicative rates stored in `calculators/currency_converter.py`. Rates are not live and may need to be updated manually.

## Project Structure

```text
7-in -1_Procalc/
|-- main.py
|-- requirements.txt
|-- README.md
|-- screenshots/
|   |-- dashboard.png
|   |-- scientific-calculator.png
|   |-- statistics-calculator.png
|   |-- finance-calculator.png
|   |-- currency-converter.png
|   |-- unit-converter.png
|   |-- bmi-calculator.png
|   `-- age-calculator.png
`-- calculators/
    |-- age_calculator.py
    |-- bmi_calculator.py
    |-- calculator.py
    |-- currency_converter.py
    |-- finance_calculator.py
    |-- statistics_calculator.py
    |-- ui_helpers.py
    `-- unit_converter.py
```

## License

No license has been specified for this project.
