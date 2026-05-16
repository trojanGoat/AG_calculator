# 📘 Neon Calc Pro: User Manual

![Neon Calc Pro Screenshot](real_hero.png)

Welcome to the definitive guide for **Neon Calc Pro**. This document provides detailed explanations of the mathematical engine, UI navigation, and advanced features.

---

## 1. The Interface Layout

### 1.1 The History Panel (Top)
The top-most region of the app displays a scrollable list of your previous calculations. This allows you to track multi-step processes without taking notes.
- **Scroll**: Use your mouse wheel to navigate past operations.
- **Persistence**: History stays active for the duration of your session.

### 1.2 The Display (Middle)
The primary high-contrast line shows your current expression. 
- **Neon Glow**: The text color shifts if an error is detected.
- **Placeholder**: Shows `0` when the display is empty.

### 1.3 The Input Grid (Bottom)
Buttons are color-coded for fast navigation:
- **Neon Green**: Numeric keys and Equals.
- **Electric Blue**: Scientific functions (`sin`, `log`, etc.).
- **Dark Gray**: Standard operators (`+`, `-`, `*`, `/`).

---

## 2. Scientific Functions

Neon Calc Pro uses a high-precision math engine based on the Python `math` library.

### 2.1 Trigonometry (`sin`, `cos`, `tan`)
Unlike many scientific calculators that default to radians, **Neon Calc Pro defaults to Degrees**.
- **Example**: `sin(90)` will return `1`.
- **Syntax**: `function(value)`. Always ensure your parentheses are closed.

### 2.2 Logarithms (`log`, `ln`)
- **`log`**: This is a Base-10 logarithm. `log(100)` returns `2`.
- **`ln`**: This is the Natural Logarithm (Base-e). `ln(e)` returns `1`.

### 2.3 Roots & Powers (`sqrt`, `^`)
- **`sqrt`**: Square root. `sqrt(16)` returns `4`.
- **`^`**: Power/Exponent. `2^3` returns `8`. (Internally processed as `**`).

---

## 3. Advanced Features

### 3.1 Implicit Multiplication
The engine is designed to understand human-readable shorthand. You do not always need the `*` symbol.
- **Supported Cases**:
  - `2pi` → `2 * 3.14159...`
  - `10 sin(30)` → `10 * 0.5`
  - `(5+5)(2)` → `10 * 2`

### 3.2 Constants (`pi`, `e`)
High-precision constants are built-in. Use them in any expression.
- *Example*: `2 * pi * 5` (Circumference of a circle with radius 5).

---

## 4. Troubleshooting

- **"Error" Message**: This usually indicates a syntax error (like unclosed parentheses) or a mathematical impossibility (like dividing by zero or `sqrt(-1)`).
- **Dependency Issues**: If the app fails to launch, ensure PyQt5 is installed:
  ```bash
  pip install PyQt5
  ```

---

## 5. Credits
This application was architected by **Antigravity** and implemented by a local **Qwen-3.5-35B** model using the `AG_delegate` orchestration pipeline.
