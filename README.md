# Scientific Calculator

A Python scientific calculator with both graphical and command-line interfaces.

## Features

### Basic Operations
- Addition, Subtraction, Multiplication, Division
- Power/Exponentiation
- Modulo

### Scientific Functions
- **Trigonometric**: sin, cos, tan
- **Roots & Powers**: √ (square root), x²
- **Logarithmic**: log (natural), log10 (base 10)
- **Other**: Absolute value, factorial

### Constants
- π (pi)
- e (Euler's number)

## Files

1. **scientific_calculator.py** - GUI version with graphical interface
2. **cli_calculator.py** - Command-line interactive calculator

## Usage

### GUI Version

```bash
python scientific_calculator.py
```

A window will open with buttons for all operations. Click buttons to build your expression, then press "=" to calculate.

**Buttons:**
- **C** - Clear all
- **DEL** - Delete last character
- **sin/cos/tan** - Trigonometric functions
- **√** - Square root
- **log/ln** - Logarithms
- **x²** - Square a number
- **x^y** - Power operation
- **±** - Toggle sign
- **1/x** - Reciprocal
- **π/e** - Mathematical constants

### CLI Version

```bash
python cli_calculator.py
```

Enter mathematical expressions directly:

**Examples:**
```
> 2 + 2
Result: 4

> sin(0)
Result: 0

> sqrt(16)
Result: 4

> 2 ** 3
Result: 8

> log(e)
Result: 1.0

> rad(90)
Result: 1.5707963267948966  # 90 degrees in radians

> history
Result: Shows last 10 calculations
```

**Commands:**
- `help` - Show available operations
- `history` - View calculation history
- `quit` or `exit` - Exit calculator

## Examples

### GUI Calculator
1. Click "7" → "+" → "5" → "=" → displays "12"
2. Click "sin" → "(" → "π" → ")" → "=" → displays "0"

### CLI Calculator
```
> 3 * 4 + 2
Result: 14

> sqrt(25) + sqrt(16)
Result: 9

> sin(pi/2)
Result: 1.0

> log10(100)
Result: 2.0
```

## Notes

- **Trigonometric functions** work with radians
- Use `rad(x)` to convert degrees to radians: `sin(rad(90))` = 1
- Use `deg(x)` to convert radians to degrees
- Division by zero will show an error
- Floating-point results are rounded to 10 decimal places
