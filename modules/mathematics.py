import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import sympy as sp
from fractions import Fraction
import math
from utils.calculations import *


def show_mathematics_tools():
    st.header("🧮 Mathematics Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Basic Calculator",
            "Scientific Calculator",
            "Programmable Calculator",
            "Fraction & Percentage Calculator",
            "Unit Converter",
            "Number System Converter",
            "Prime Number Tools",
            "LCM & GCD Tools",
            "Complex Number Tools",
            "Equation Solver",
            "Graph Plotter"
        ]
    )

    if tool == "Basic Calculator":
        basic_calculator()
    elif tool == "Scientific Calculator":
        scientific_calculator()
    elif tool == "Programmable Calculator":
        programmable_calculator()
    elif tool == "Fraction & Percentage Calculator":
        fraction_percentage_calculator()
    elif tool == "Unit Converter":
        unit_converter()
    elif tool == "Number System Converter":
        number_system_converter()
    elif tool == "Prime Number Tools":
        prime_number_tools()
    elif tool == "LCM & GCD Tools":
        lcm_gcd_tools()
    elif tool == "Complex Number Tools":
        complex_number_tools()
    elif tool == "Equation Solver":
        equation_solver()
    elif tool == "Graph Plotter":
        graph_plotter()


def basic_calculator():
    st.subheader("Basic Calculator")

    col1, col2 = st.columns(2)

    with col1:
        num1 = st.number_input("First Number", value=0.0)
        operation = st.selectbox("Operation", ["+", "-", "*", "/", "^"])
        num2 = st.number_input("Second Number", value=0.0)

    with col2:
        if st.button("Calculate", use_container_width=True):
            try:
                if operation == "+":
                    result = num1 + num2
                elif operation == "-":
                    result = num1 - num2
                elif operation == "*":
                    result = num1 * num2
                elif operation == "/":
                    if num2 != 0:
                        result = num1 / num2
                    else:
                        st.error("Cannot divide by zero!")
                        return
                elif operation == "^":
                    result = num1 ** num2

                st.success(f"Result: {result}")

                # Show calculation steps
                st.write(f"**Calculation:** {num1} {operation} {num2} = {result}")

            except Exception as e:
                st.error(f"Error: {str(e)}")


def scientific_calculator():
    st.subheader("Scientific Calculator")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Basic Operations**")
        num = st.number_input("Enter Number", value=0.0)

        operation = st.selectbox("Select Function", [
            "sin", "cos", "tan", "asin", "acos", "atan",
            "log", "ln", "exp", "sqrt", "factorial", "abs"
        ])

        if st.button("Calculate Function"):
            try:
                if operation == "sin":
                    result = math.sin(math.radians(num))
                elif operation == "cos":
                    result = math.cos(math.radians(num))
                elif operation == "tan":
                    result = math.tan(math.radians(num))
                elif operation == "asin":
                    result = math.degrees(math.asin(num))
                elif operation == "acos":
                    result = math.degrees(math.acos(num))
                elif operation == "atan":
                    result = math.degrees(math.atan(num))
                elif operation == "log":
                    result = math.log10(num)
                elif operation == "ln":
                    result = math.log(num)
                elif operation == "exp":
                    result = math.exp(num)
                elif operation == "sqrt":
                    result = math.sqrt(num)
                elif operation == "factorial":
                    result = math.factorial(int(num))
                elif operation == "abs":
                    result = abs(num)

                st.success(f"{operation}({num}) = {result}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with col2:
        st.write("**Constants**")
        if st.button("π (Pi)"):
            st.write(f"π = {math.pi}")
        if st.button("e (Euler's Number)"):
            st.write(f"e = {math.e}")
        if st.button("φ (Golden Ratio)"):
            st.write(f"φ = {(1 + math.sqrt(5)) / 2}")


def programmable_calculator():
    st.subheader("Programmable Calculator")

    st.write("Enter mathematical expressions using Python syntax:")

    expression = st.text_area(
        "Expression",
        value="2 * 3 + 4 ** 2",
        help="Use Python syntax: +, -, *, /, **, sqrt(), sin(), cos(), tan(), log(), exp()"
    )

    if st.button("Evaluate"):
        try:
            # Safe evaluation with limited namespace
            safe_dict = {
                "__builtins__": {},
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log,
                "exp": math.exp,
                "pi": math.pi,
                "e": math.e
            }

            result = eval(expression, safe_dict)
            st.success(f"Result: {result}")

        except Exception as e:
            st.error(f"Error: {str(e)}")


def fraction_percentage_calculator():
    st.subheader("Fraction & Percentage Calculator")

    tab1, tab2 = st.tabs(["Fractions", "Percentages"])

    with tab1:
        st.write("**Fraction Operations**")
        col1, col2 = st.columns(2)

        with col1:
            st.write("First Fraction")
            num1 = st.number_input("Numerator 1", value=1)
            den1 = st.number_input("Denominator 1", value=2)

        with col2:
            st.write("Second Fraction")
            num2 = st.number_input("Numerator 2", value=1)
            den2 = st.number_input("Denominator 2", value=3)

        operation = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide"])

        if st.button("Calculate Fractions"):
            try:
                frac1 = Fraction(int(num1), int(den1))
                frac2 = Fraction(int(num2), int(den2))

                if operation == "Add":
                    result = frac1 + frac2
                elif operation == "Subtract":
                    result = frac1 - frac2
                elif operation == "Multiply":
                    result = frac1 * frac2
                elif operation == "Divide":
                    result = frac1 / frac2

                st.success(f"Result: {result} = {float(result):.6f}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.write("**Percentage Calculations**")

        calc_type = st.selectbox("Calculation Type", [
            "Percentage of a number",
            "What percentage is X of Y",
            "Percentage increase/decrease"
        ])

        if calc_type == "Percentage of a number":
            percentage = st.number_input("Percentage", value=25.0)
            number = st.number_input("Number", value=200.0)

            if st.button("Calculate"):
                result = (percentage / 100) * number
                st.success(f"{percentage}% of {number} = {result}")

        elif calc_type == "What percentage is X of Y":
            x = st.number_input("X (part)", value=50.0)
            y = st.number_input("Y (whole)", value=200.0)

            if st.button("Calculate"):
                if y != 0:
                    result = (x / y) * 100
                    st.success(f"{x} is {result}% of {y}")
                else:
                    st.error("Cannot divide by zero!")


def unit_converter():
    st.subheader("Unit Converter")

    category = st.selectbox("Category", [
        "Length", "Weight", "Temperature", "Volume", "Area", "Time", "Speed"
    ])

    if category == "Length":
        units = ["meters", "kilometers", "centimeters", "millimeters", "inches", "feet", "yards", "miles"]
        conversions = {
            "meters": 1.0,
            "kilometers": 0.001,
            "centimeters": 100.0,
            "millimeters": 1000.0,
            "inches": 39.3701,
            "feet": 3.28084,
            "yards": 1.09361,
            "miles": 0.000621371
        }
    elif category == "Weight":
        units = ["kilograms", "grams", "pounds", "ounces", "tons"]
        conversions = {
            "kilograms": 1.0,
            "grams": 1000.0,
            "pounds": 2.20462,
            "ounces": 35.274,
            "tons": 0.001
        }
    elif category == "Temperature":
        st.write("**Temperature Converter**")
        temp = st.number_input("Temperature Value", value=0.0)
        from_unit = st.selectbox("From", ["Celsius", "Fahrenheit", "Kelvin"])
        to_unit = st.selectbox("To", ["Celsius", "Fahrenheit", "Kelvin"])

        if st.button("Convert Temperature"):
            result = convert_temperature(temp, from_unit, to_unit)
            st.success(f"{temp}° {from_unit} = {result:.2f}° {to_unit}")
        return

    if category != "Temperature":
        col1, col2 = st.columns(2)

        with col1:
            value = st.number_input("Value", value=1.0)
            from_unit = st.selectbox("From Unit", units)

        with col2:
            to_unit = st.selectbox("To Unit", units)

        if st.button("Convert"):
            # Convert to base unit first, then to target unit
            base_value = value / conversions[from_unit]
            result = base_value * conversions[to_unit]

            st.success(f"{value} {from_unit} = {result:.6f} {to_unit}")


def convert_temperature(temp, from_unit, to_unit):
    # Convert to Celsius first
    if from_unit == "Fahrenheit":
        celsius = (temp - 32) * 5 / 9
    elif from_unit == "Kelvin":
        celsius = temp - 273.15
    else:
        celsius = temp

    # Convert from Celsius to target
    if to_unit == "Fahrenheit":
        return celsius * 9 / 5 + 32
    elif to_unit == "Kelvin":
        return celsius + 273.15
    else:
        return celsius


def number_system_converter():
    st.subheader("Number System Converter")

    number = st.text_input("Enter Number", value="10")
    from_base = st.selectbox("From Base", [2, 8, 10, 16], index=2)

    if st.button("Convert"):
        try:
            # Convert to decimal first
            decimal_value = int(number, from_base)

            st.write("**Results:**")
            st.write(f"Binary (Base 2): {bin(decimal_value)[2:]}")
            st.write(f"Octal (Base 8): {oct(decimal_value)[2:]}")
            st.write(f"Decimal (Base 10): {decimal_value}")
            st.write(f"Hexadecimal (Base 16): {hex(decimal_value)[2:].upper()}")

        except ValueError:
            st.error("Invalid number for the specified base!")


def prime_number_tools():
    st.subheader("Prime Number Tools")

    tool = st.selectbox("Tool", ["Check Prime", "Generate Primes", "Prime Factorization"])

    if tool == "Check Prime":
        num = st.number_input("Number to Check", value=17, min_value=2)

        if st.button("Check Prime"):
            is_prime = check_prime(num)
            if is_prime:
                st.success(f"{num} is a prime number!")
            else:
                st.error(f"{num} is not a prime number.")

    elif tool == "Generate Primes":
        limit = st.number_input("Generate primes up to", value=100, min_value=2)

        if st.button("Generate"):
            primes = generate_primes(limit)
            st.write(f"**Prime numbers up to {limit}:**")
            st.write(primes)
            st.write(f"**Count:** {len(primes)} prime numbers")

    elif tool == "Prime Factorization":
        num = st.number_input("Number to Factorize", value=60, min_value=2)

        if st.button("Factorize"):
            factors = prime_factorization(num)
            st.write(f"**Prime factorization of {num}:**")
            st.write(" × ".join(map(str, factors)))


def lcm_gcd_tools():
    st.subheader("LCM & GCD Tools")

    numbers_input = st.text_input("Enter numbers (comma-separated)", value="12, 18, 24")

    if st.button("Calculate LCM & GCD"):
        try:
            numbers = [int(x.strip()) for x in numbers_input.split(",")]

            if len(numbers) < 2:
                st.error("Please enter at least 2 numbers.")
                return

            # Calculate GCD
            gcd_result = numbers[0]
            for num in numbers[1:]:
                gcd_result = math.gcd(gcd_result, num)

            # Calculate LCM
            lcm_result = numbers[0]
            for num in numbers[1:]:
                lcm_result = abs(lcm_result * num) // math.gcd(lcm_result, num)

            st.success(f"**Numbers:** {numbers}")
            st.success(f"**GCD:** {gcd_result}")
            st.success(f"**LCM:** {lcm_result}")

        except ValueError:
            st.error("Please enter valid integers.")


def complex_number_tools():
    st.subheader("Complex Number Tools")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**First Complex Number**")
        real1 = st.number_input("Real part", value=3.0, key="real1")
        imag1 = st.number_input("Imaginary part", value=4.0, key="imag1")

    with col2:
        st.write("**Second Complex Number**")
        real2 = st.number_input("Real part", value=1.0, key="real2")
        imag2 = st.number_input("Imaginary part", value=2.0, key="imag2")

    operation = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide", "Magnitude", "Conjugate"])

    if st.button("Calculate"):
        z1 = complex(real1, imag1)
        z2 = complex(real2, imag2)

        if operation == "Add":
            result = z1 + z2
        elif operation == "Subtract":
            result = z1 - z2
        elif operation == "Multiply":
            result = z1 * z2
        elif operation == "Divide":
            result = z1 / z2
        elif operation == "Magnitude":
            result1 = abs(z1)
            result2 = abs(z2)
            st.success(f"|{z1}| = {result1:.4f}")
            st.success(f"|{z2}| = {result2:.4f}")
            return
        elif operation == "Conjugate":
            result1 = z1.conjugate()
            result2 = z2.conjugate()
            st.success(f"Conjugate of {z1} = {result1}")
            st.success(f"Conjugate of {z2} = {result2}")
            return

        st.success(f"Result: {result}")


def equation_solver():
    st.subheader("Equation Solver")

    equation_type = st.selectbox("Equation Type", [
        "Linear (ax + b = 0)",
        "Quadratic (ax² + bx + c = 0)",
        "System of Linear Equations",
        "General Equation"
    ])

    if equation_type == "Linear (ax + b = 0)":
        col1, col2 = st.columns(2)
        with col1:
            a = st.number_input("Coefficient a", value=2.0)
        with col2:
            b = st.number_input("Coefficient b", value=-6.0)

        if st.button("Solve Linear"):
            if a != 0:
                x = -b / a
                st.success(f"Solution: x = {x}")
            else:
                st.error("Coefficient 'a' cannot be zero for a linear equation.")

    elif equation_type == "Quadratic (ax² + bx + c = 0)":
        col1, col2, col3 = st.columns(3)
        with col1:
            a = st.number_input("Coefficient a", value=1.0, key="quad_a")
        with col2:
            b = st.number_input("Coefficient b", value=-5.0, key="quad_b")
        with col3:
            c = st.number_input("Coefficient c", value=6.0, key="quad_c")

        if st.button("Solve Quadratic"):
            discriminant = b ** 2 - 4 * a * c

            if discriminant > 0:
                x1 = (-b + math.sqrt(discriminant)) / (2 * a)
                x2 = (-b - math.sqrt(discriminant)) / (2 * a)
                st.success(f"Two real solutions:")
                st.success(f"x₁ = {x1:.4f}")
                st.success(f"x₂ = {x2:.4f}")
            elif discriminant == 0:
                x = -b / (2 * a)
                st.success(f"One real solution: x = {x:.4f}")
            else:
                real_part = -b / (2 * a)
                imag_part = math.sqrt(-discriminant) / (2 * a)
                st.success(f"Two complex solutions:")
                st.success(f"x₁ = {real_part:.4f} + {imag_part:.4f}i")
                st.success(f"x₂ = {real_part:.4f} - {imag_part:.4f}i")


def graph_plotter():
    st.subheader("Graph Plotter")

    plot_type = st.selectbox("Plot Type", ["Function Plot", "Parametric Plot", "Data Points"])

    if plot_type == "Function Plot":
        function = st.text_input("Function f(x)", value="x**2 - 4*x + 3")
        x_min = st.number_input("X minimum", value=-10.0)
        x_max = st.number_input("X maximum", value=10.0)

        if st.button("Plot Function"):
            try:
                x = np.linspace(x_min, x_max, 1000)
                # Safe evaluation
                safe_dict = {
                    "__builtins__": {},
                    "x": x,
                    "sin": np.sin,
                    "cos": np.cos,
                    "tan": np.tan,
                    "exp": np.exp,
                    "log": np.log,
                    "sqrt": np.sqrt,
                    "pi": np.pi,
                    "e": np.e
                }

                y = eval(function, safe_dict)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=f'f(x) = {function}'))
                fig.update_layout(
                    title=f"Graph of f(x) = {function}",
                    xaxis_title="x",
                    yaxis_title="f(x)",
                    grid=True
                )

                st.plotly_chart(fig, use_container_width=True)

            except Exception as e:
                st.error(f"Error plotting function: {str(e)}")
