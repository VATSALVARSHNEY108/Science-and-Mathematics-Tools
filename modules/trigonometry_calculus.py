import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import sympy as sp
import math
from sympy import symbols, sin, cos, tan, exp, log, diff, integrate, limit, series, oo


def show_trigonometry_calculus_tools():
    st.header("📊 Trigonometry & Calculus Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Trigonometric Calculators",
            "Inverse Trigonometric Functions",
            "Integration Tools",
            "Differentiation Tools",
            "Limits & Series Calculators",
            "Partial Derivatives Calculator",
            "Fourier & Laplace Transform Calculators"
        ]
    )

    if tool == "Trigonometric Calculators":
        trigonometric_calculators()
    elif tool == "Inverse Trigonometric Functions":
        inverse_trig_functions()
    elif tool == "Integration Tools":
        integration_tools()
    elif tool == "Differentiation Tools":
        differentiation_tools()
    elif tool == "Limits & Series Calculators":
        limits_series_calculators()
    elif tool == "Partial Derivatives Calculator":
        partial_derivatives_calculator()
    elif tool == "Fourier & Laplace Transform Calculators":
        transform_calculators()


def trigonometric_calculators():
    st.subheader("Trigonometric Calculators")

    tab1, tab2, tab3 = st.tabs(["Basic Trig", "Identities", "Graphing"])

    with tab1:
        st.write("**Basic Trigonometric Functions**")

        col1, col2 = st.columns(2)

        with col1:
            angle = st.number_input("Angle", value=30.0)
            unit = st.radio("Unit", ["Degrees", "Radians"])

        with col2:
            functions = st.multiselect(
                "Functions to Calculate",
                ["sin", "cos", "tan", "csc", "sec", "cot"],
                default=["sin", "cos", "tan"]
            )

        if st.button("Calculate Trigonometric Values"):
            # Convert to radians if necessary
            if unit == "Degrees":
                angle_rad = math.radians(angle)
                display_angle = f"{angle}°"
            else:
                angle_rad = angle
                display_angle = f"{angle} rad"

            st.write(f"**Results for {display_angle}:**")

            try:
                results = {}

                if "sin" in functions:
                    results["sin"] = math.sin(angle_rad)
                if "cos" in functions:
                    results["cos"] = math.cos(angle_rad)
                if "tan" in functions:
                    results["tan"] = math.tan(angle_rad)
                if "csc" in functions:
                    sin_val = math.sin(angle_rad)
                    if abs(sin_val) > 1e-10:
                        results["csc"] = 1 / sin_val
                    else:
                        results["csc"] = "undefined"
                if "sec" in functions:
                    cos_val = math.cos(angle_rad)
                    if abs(cos_val) > 1e-10:
                        results["sec"] = 1 / cos_val
                    else:
                        results["sec"] = "undefined"
                if "cot" in functions:
                    tan_val = math.tan(angle_rad)
                    if abs(tan_val) > 1e-10:
                        results["cot"] = 1 / tan_val
                    else:
                        results["cot"] = "undefined"

                for func, value in results.items():
                    if isinstance(value, str):
                        st.write(f"{func}({display_angle}) = {value}")
                    else:
                        st.write(f"{func}({display_angle}) = {value:.6f}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.write("**Trigonometric Identities Verification**")

        identity = st.selectbox("Identity", [
            "sin²(x) + cos²(x) = 1",
            "tan(x) = sin(x)/cos(x)",
            "sin(2x) = 2sin(x)cos(x)",
            "cos(2x) = cos²(x) - sin²(x)",
            "sin(x+y) = sin(x)cos(y) + cos(x)sin(y)",
            "cos(x+y) = cos(x)cos(y) - sin(x)sin(y)"
        ])

        if identity in ["sin(x+y) = sin(x)cos(y) + cos(x)sin(y)", "cos(x+y) = cos(x)cos(y) - sin(x)sin(y)"]:
            col1, col2 = st.columns(2)
            with col1:
                x = st.number_input("x (degrees)", value=30.0, key="x_identity")
            with col2:
                y = st.number_input("y (degrees)", value=45.0, key="y_identity")
        else:
            x = st.number_input("x (degrees)", value=30.0, key="x_single")

        if st.button("Verify Identity"):
            x_rad = math.radians(x)

            if identity == "sin²(x) + cos²(x) = 1":
                left = math.sin(x_rad) ** 2 + math.cos(x_rad) ** 2
                right = 1
                st.write(f"sin²({x}°) + cos²({x}°) = {left:.10f}")
                st.write(f"Expected: {right}")
                st.write(f"Difference: {abs(left - right):.2e}")

            elif identity == "tan(x) = sin(x)/cos(x)":
                left = math.tan(x_rad)
                right = math.sin(x_rad) / math.cos(x_rad) if abs(math.cos(x_rad)) > 1e-10 else float('inf')
                st.write(f"tan({x}°) = {left:.6f}")
                st.write(f"sin({x}°)/cos({x}°) = {right:.6f}")
                st.write(f"Difference: {abs(left - right):.2e}")

            elif identity == "sin(2x) = 2sin(x)cos(x)":
                left = math.sin(2 * x_rad)
                right = 2 * math.sin(x_rad) * math.cos(x_rad)
                st.write(f"sin(2×{x}°) = {left:.6f}")
                st.write(f"2sin({x}°)cos({x}°) = {right:.6f}")
                st.write(f"Difference: {abs(left - right):.2e}")

    with tab3:
        st.write("**Trigonometric Function Graphing**")

        function = st.selectbox("Function", ["sin(x)", "cos(x)", "tan(x)", "sec(x)", "csc(x)", "cot(x)"])

        col1, col2 = st.columns(2)
        with col1:
            x_min = st.number_input("X min (radians)", value=-2 * math.pi)
        with col2:
            x_max = st.number_input("X max (radians)", value=2 * math.pi)

        if st.button("Plot Function"):
            x = np.linspace(x_min, x_max, 1000)

            if function == "sin(x)":
                y = np.sin(x)
            elif function == "cos(x)":
                y = np.cos(x)
            elif function == "tan(x)":
                y = np.tan(x)
                # Handle discontinuities
                y = np.where(np.abs(y) > 10, np.nan, y)
            elif function == "sec(x)":
                y = 1 / np.cos(x)
                y = np.where(np.abs(y) > 10, np.nan, y)
            elif function == "csc(x)":
                y = 1 / np.sin(x)
                y = np.where(np.abs(y) > 10, np.nan, y)
            elif function == "cot(x)":
                y = 1 / np.tan(x)
                y = np.where(np.abs(y) > 10, np.nan, y)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=function))
            fig.update_layout(
                title=f"Graph of {function}",
                xaxis_title="x (radians)",
                yaxis_title="y",
                grid=True
            )

            st.plotly_chart(fig, use_container_width=True)


def inverse_trig_functions():
    st.subheader("Inverse Trigonometric Functions")

    col1, col2 = st.columns(2)

    with col1:
        value = st.number_input("Input Value", value=0.5, min_value=-1.0, max_value=1.0)
        function = st.selectbox("Function", ["arcsin", "arccos", "arctan"])

    with col2:
        unit = st.radio("Output Unit", ["Radians", "Degrees"])

    if st.button("Calculate Inverse"):
        try:
            if function == "arcsin":
                if -1 <= value <= 1:
                    result_rad = math.asin(value)
                else:
                    st.error("Value must be between -1 and 1 for arcsin")
                    return
            elif function == "arccos":
                if -1 <= value <= 1:
                    result_rad = math.acos(value)
                else:
                    st.error("Value must be between -1 and 1 for arccos")
                    return
            elif function == "arctan":
                result_rad = math.atan(value)

            if unit == "Degrees":
                result = math.degrees(result_rad)
                unit_symbol = "°"
            else:
                result = result_rad
                unit_symbol = " rad"

            st.success(f"{function}({value}) = {result:.6f}{unit_symbol}")

            # Show verification
            if function == "arcsin":
                verification = math.sin(result_rad)
            elif function == "arccos":
                verification = math.cos(result_rad)
            elif function == "arctan":
                verification = math.tan(result_rad)

            st.write(f"**Verification:** {function.replace('arc', '')}({result:.6f}{unit_symbol}) = {verification:.6f}")

        except Exception as e:
            st.error(f"Error: {str(e)}")


def integration_tools():
    st.subheader("Integration Tools")

    tab1, tab2, tab3 = st.tabs(["Indefinite Integral", "Definite Integral", "Numerical Integration"])

    with tab1:
        st.write("**Indefinite Integration (Symbolic)**")

        function = st.text_input("Function f(x)", value="x**2 + 2*x + 1")
        variable = st.text_input("Variable", value="x")

        if st.button("Integrate (Indefinite)"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                integral = integrate(f, x)

                st.success(f"∫ {function} d{variable} = {integral} + C")

                # Show LaTeX representation
                st.latex(f"\\int {sp.latex(f)} \\, d{variable} = {sp.latex(integral)} + C")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.write("**Definite Integration**")

        function = st.text_input("Function f(x)", value="x**2", key="def_func")
        variable = st.text_input("Variable", value="x", key="def_var")

        col1, col2 = st.columns(2)
        with col1:
            lower = st.number_input("Lower limit", value=0.0)
        with col2:
            upper = st.number_input("Upper limit", value=2.0)

        if st.button("Integrate (Definite)"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                # Symbolic integration
                integral = integrate(f, (x, lower, upper))

                st.success(f"∫[{lower} to {upper}] {function} d{variable} = {float(integral):.6f}")

                # Show LaTeX representation
                st.latex(f"\\int_{{{lower}}}^{{{upper}}} {sp.latex(f)} \\, d{variable} = {sp.latex(integral)}")

                # Plot the function and shaded area
                x_vals = np.linspace(lower - 1, upper + 1, 1000)

                # Safe evaluation for plotting
                f_lambdified = sp.lambdify(x, f, 'numpy')
                y_vals = f_lambdified(x_vals)

                # Create shaded region
                x_fill = np.linspace(lower, upper, 100)
                y_fill = f_lambdified(x_fill)

                fig = go.Figure()

                # Function curve
                fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name=f'f(x) = {function}'))

                # Shaded area
                fig.add_trace(go.Scatter(
                    x=np.concatenate([x_fill, [upper, lower]]),
                    y=np.concatenate([y_fill, [0, 0]]),
                    fill='toself',
                    fillcolor='rgba(0,100,80,0.3)',
                    line=dict(color='rgba(255,255,255,0)'),
                    name='Integrated Area'
                ))

                fig.update_layout(
                    title=f"Definite Integral: ∫[{lower} to {upper}] {function} dx = {float(integral):.6f}",
                    xaxis_title="x",
                    yaxis_title="f(x)",
                    grid=True
                )

                st.plotly_chart(fig, use_container_width=True)

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab3:
        st.write("**Numerical Integration Methods**")

        function = st.text_input("Function f(x)", value="sin(x)", key="num_func")

        col1, col2, col3 = st.columns(3)
        with col1:
            lower = st.number_input("Lower limit", value=0.0, key="num_lower")
        with col2:
            upper = st.number_input("Upper limit", value=math.pi, key="num_upper")
        with col3:
            n = st.number_input("Number of intervals", value=100, min_value=1, max_value=10000)

        method = st.selectbox("Method", ["Trapezoidal Rule", "Simpson's Rule", "Midpoint Rule"])

        if st.button("Numerical Integration"):
            try:
                x = symbols('x')
                f = sp.sympify(function)
                f_func = sp.lambdify(x, f, 'numpy')

                h = (upper - lower) / n
                x_vals = np.linspace(lower, upper, n + 1)
                y_vals = f_func(x_vals)

                if method == "Trapezoidal Rule":
                    result = h * (y_vals[0] / 2 + np.sum(y_vals[1:-1]) + y_vals[-1] / 2)
                elif method == "Simpson's Rule":
                    if n % 2 != 0:
                        st.error("Simpson's rule requires an even number of intervals")
                        return
                    result = h / 3 * (y_vals[0] + 4 * np.sum(y_vals[1::2]) + 2 * np.sum(y_vals[2:-1:2]) + y_vals[-1])
                elif method == "Midpoint Rule":
                    x_mid = (x_vals[:-1] + x_vals[1:]) / 2
                    y_mid = f_func(x_mid)
                    result = h * np.sum(y_mid)

                st.success(f"**{method} Result:** {result:.8f}")

                # Compare with exact result if possible
                try:
                    exact = float(integrate(f, (x, lower, upper)))
                    error = abs(result - exact)
                    st.write(f"**Exact value:** {exact:.8f}")
                    st.write(f"**Absolute error:** {error:.2e}")
                    st.write(f"**Relative error:** {error / abs(exact) * 100:.4f}%")
                except:
                    st.write("Could not compute exact value for comparison")

            except Exception as e:
                st.error(f"Error: {str(e)}")


def differentiation_tools():
    st.subheader("Differentiation Tools")

    tab1, tab2, tab3 = st.tabs(["First Derivative", "Higher Derivatives", "Implicit Differentiation"])

    with tab1:
        st.write("**First Derivative (Symbolic)**")

        function = st.text_input("Function f(x)", value="x**3 + 2*x**2 - 5*x + 1")
        variable = st.text_input("Variable", value="x")

        if st.button("Differentiate"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                derivative = diff(f, x)

                st.success(f"f(x) = {function}")
                st.success(f"f'(x) = {derivative}")

                # Show LaTeX representation
                st.latex(f"\\frac{{d}}{{d{variable}}} \\left( {sp.latex(f)} \\right) = {sp.latex(derivative)}")

                # Plot function and derivative
                x_vals = np.linspace(-5, 5, 1000)

                f_func = sp.lambdify(x, f, 'numpy')
                df_func = sp.lambdify(x, derivative, 'numpy')

                y_vals = f_func(x_vals)
                dy_vals = df_func(x_vals)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name=f'f(x) = {function}'))
                fig.add_trace(go.Scatter(x=x_vals, y=dy_vals, mode='lines', name=f"f'(x) = {derivative}"))

                fig.update_layout(
                    title="Function and its Derivative",
                    xaxis_title="x",
                    yaxis_title="y",
                    grid=True
                )

                st.plotly_chart(fig, use_container_width=True)

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.write("**Higher Order Derivatives**")

        function = st.text_input("Function f(x)", value="sin(x)", key="higher_func")
        variable = st.text_input("Variable", value="x", key="higher_var")
        order = st.number_input("Order of derivative", value=2, min_value=1, max_value=10)

        if st.button("Calculate Higher Derivative"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                derivatives = [f]
                current = f

                for i in range(1, order + 1):
                    current = diff(current, x)
                    derivatives.append(current)

                st.write("**Derivatives:**")
                st.write(f"f(x) = {function}")

                for i in range(1, order + 1):
                    if i == 1:
                        notation = "f'(x)"
                    elif i == 2:
                        notation = 'f"(x)'
                    else:
                        notation = f"f^({i})(x)"

                    st.write(f"{notation} = {derivatives[i]}")

                # Plot all derivatives
                x_vals = np.linspace(-2 * math.pi, 2 * math.pi, 1000)

                fig = go.Figure()
                colors = ['blue', 'red', 'green', 'orange', 'purple']

                for i in range(min(order + 1, 5)):  # Plot up to 5 functions
                    func = sp.lambdify(x, derivatives[i], 'numpy')
                    y_vals = func(x_vals)

                    if i == 0:
                        name = "f(x)"
                    elif i == 1:
                        name = "f'(x)"
                    elif i == 2:
                        name = 'f"(x)'
                    else:
                        name = f"f^({i})(x)"

                    fig.add_trace(go.Scatter(
                        x=x_vals, y=y_vals, mode='lines',
                        name=name, line=dict(color=colors[i % len(colors)])
                    ))

                fig.update_layout(
                    title=f"Function and its Derivatives up to Order {order}",
                    xaxis_title="x",
                    yaxis_title="y",
                    grid=True
                )

                st.plotly_chart(fig, use_container_width=True)

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab3:
        st.write("**Implicit Differentiation**")
        st.write("For equations of the form F(x,y) = 0, find dy/dx")

        equation = st.text_input("Equation F(x,y) = 0", value="x**2 + y**2 - 25")

        if st.button("Implicit Differentiation"):
            try:
                x, y = symbols('x y')
                F = sp.sympify(equation)

                # Calculate dF/dx and dF/dy
                dF_dx = diff(F, x)
                dF_dy = diff(F, y)

                # dy/dx = -(dF/dx)/(dF/dy)
                dy_dx = -dF_dx / dF_dy
                dy_dx_simplified = sp.simplify(dy_dx)

                st.success(f"Equation: {equation} = 0")
                st.success(f"dy/dx = {dy_dx_simplified}")

                # Show step by step
                st.write("**Step by step:**")
                st.write(f"∂F/∂x = {dF_dx}")
                st.write(f"∂F/∂y = {dF_dy}")
                st.write(f"dy/dx = -(∂F/∂x)/(∂F/∂y) = {dy_dx_simplified}")

            except Exception as e:
                st.error(f"Error: {str(e)}")


def limits_series_calculators():
    st.subheader("Limits & Series Calculators")

    tab1, tab2, tab3 = st.tabs(["Limits", "Taylor Series", "Sequences & Series"])

    with tab1:
        st.write("**Limit Calculator**")

        function = st.text_input("Function f(x)", value="sin(x)/x")
        variable = st.text_input("Variable", value="x")
        approach = st.text_input("x approaches (use 'oo' for infinity)", value="0")
        direction = st.selectbox("Direction", ["Both sides", "From left (-)", "From right (+)"])

        if st.button("Calculate Limit"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                if approach == "oo":
                    limit_point = oo
                elif approach == "-oo":
                    limit_point = -oo
                else:
                    limit_point = float(approach)

                if direction == "Both sides":
                    result = limit(f, x, limit_point)
                elif direction == "From left (-)":
                    result = limit(f, x, limit_point, '-')
                elif direction == "From right (+)":
                    result = limit(f, x, limit_point, '+')

                st.success(f"lim (x → {approach}) {function} = {result}")

                # Show LaTeX
                if approach == "oo":
                    approach_latex = "\\infty"
                elif approach == "-oo":
                    approach_latex = "-\\infty"
                else:
                    approach_latex = approach

                direction_symbol = ""
                if direction == "From left (-)":
                    direction_symbol = "^-"
                elif direction == "From right (+)":
                    direction_symbol = "^+"

                st.latex(f"\\lim_{{x \\to {approach_latex}{direction_symbol}}} {sp.latex(f)} = {sp.latex(result)}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.write("**Taylor Series Expansion**")

        function = st.text_input("Function f(x)", value="exp(x)", key="taylor_func")
        variable = st.text_input("Variable", value="x", key="taylor_var")
        center = st.number_input("Expansion point (a)", value=0.0)
        order = st.number_input("Order (n)", value=5, min_value=1, max_value=20)

        if st.button("Taylor Series"):
            try:
                x = symbols(variable)
                f = sp.sympify(function)

                taylor_series = series(f, x, center, order + 1).removeO()

                st.success(f"Taylor series of {function} about x = {center}:")
                st.success(f"{taylor_series}")

                # Show LaTeX
                st.latex(f"{sp.latex(f)} = {sp.latex(taylor_series)} + O((x-{center})^{{{order + 1}}})")

                # Plot comparison
                x_vals = np.linspace(center - 2, center + 2, 1000)

                f_func = sp.lambdify(x, f, 'numpy')
                taylor_func = sp.lambdify(x, taylor_series, 'numpy')

                try:
                    y_original = f_func(x_vals)
                    y_taylor = taylor_func(x_vals)

                    fig = go.Figure()
                    fig.add_trace(go.Scatter(x=x_vals, y=y_original, mode='lines',
                                             name=f'Original: {function}'))
                    fig.add_trace(go.Scatter(x=x_vals, y=y_taylor, mode='lines',
                                             name=f'Taylor Series (order {order})'))

                    fig.update_layout(
                        title=f"Taylor Series Approximation (order {order})",
                        xaxis_title="x",
                        yaxis_title="f(x)",
                        grid=True
                    )

                    st.plotly_chart(fig, use_container_width=True)

                except:
                    st.write("Could not plot comparison (possibly due to complex values)")

            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab3:
        st.write("**Sequences & Series**")

        sequence_type = st.selectbox("Type", ["Arithmetic Sequence", "Geometric Series", "General Sequence"])

        if sequence_type == "Arithmetic Sequence":
            col1, col2, col3 = st.columns(3)
            with col1:
                a1 = st.number_input("First term (a₁)", value=2.0)
            with col2:
                d = st.number_input("Common difference (d)", value=3.0)
            with col3:
                n = st.number_input("Number of terms", value=10, min_value=1)

            if st.button("Arithmetic Sequence"):
                # Generate sequence
                sequence = [a1 + (i - 1) * d for i in range(1, n + 1)]

                # nth term
                an = a1 + (n - 1) * d

                # Sum of n terms
                sum_n = n / 2 * (2 * a1 + (n - 1) * d)

                st.write(f"**Arithmetic Sequence:**")
                st.write(f"First {n} terms: {sequence}")
                st.write(f"nth term: a₍{n}₎ = {an}")
                st.write(f"Sum of {n} terms: S₍{n}₎ = {sum_n}")

                # Formula
                st.write(f"**General term:** aₙ = {a1} + (n-1)×{d}")
                st.write(f"**Sum formula:** Sₙ = n/2 × [2×{a1} + (n-1)×{d}]")

        elif sequence_type == "Geometric Series":
            col1, col2, col3 = st.columns(3)
            with col1:
                a = st.number_input("First term (a)", value=2.0)
            with col2:
                r = st.number_input("Common ratio (r)", value=0.5)
            with col3:
                n = st.number_input("Number of terms", value=10, min_value=1)

            if st.button("Geometric Series"):
                # Generate sequence
                sequence = [a * r ** (i - 1) for i in range(1, n + 1)]

                # nth term
                an = a * r ** (n - 1)

                # Sum of n terms
                if abs(r - 1) > 1e-10:
                    sum_n = a * (1 - r ** n) / (1 - r)
                else:
                    sum_n = n * a

                st.write(f"**Geometric Series:**")
                st.write(f"First {n} terms: {[round(x, 6) for x in sequence]}")
                st.write(f"nth term: a₍{n}₎ = {an:.6f}")
                st.write(f"Sum of {n} terms: S₍{n}₎ = {sum_n:.6f}")

                # Convergence for infinite series
                if abs(r) < 1:
                    sum_infinity = a / (1 - r)
                    st.write(f"**Sum to infinity:** S∞ = {sum_infinity:.6f}")
                elif abs(r) > 1:
                    st.write("**Series diverges** (|r| > 1)")
                else:
                    st.write("**Series diverges** (|r| = 1, r ≠ 1)")


def partial_derivatives_calculator():
    st.subheader("Partial Derivatives Calculator")

    function = st.text_input("Function f(x,y)", value="x**2*y + sin(x*y)")

    if st.button("Calculate Partial Derivatives"):
        try:
            x, y = symbols('x y')
            f = sp.sympify(function)

            # First order partial derivatives
            fx = diff(f, x)
            fy = diff(f, y)

            # Second order partial derivatives
            fxx = diff(fx, x)
            fyy = diff(fy, y)
            fxy = diff(fx, y)
            fyx = diff(fy, x)

            st.write(f"**Function:** f(x,y) = {function}")
            st.write("**First Order Partial Derivatives:**")
            st.write(f"∂f/∂x = {fx}")
            st.write(f"∂f/∂y = {fy}")

            st.write("**Second Order Partial Derivatives:**")
            st.write(f"∂²f/∂x² = {fxx}")
            st.write(f"∂²f/∂y² = {fyy}")
            st.write(f"∂²f/∂x∂y = {fxy}")
            st.write(f"∂²f/∂y∂x = {fyx}")

            # Check if mixed partials are equal (Clairaut's theorem)
            if sp.simplify(fxy - fyx) == 0:
                st.success("✓ Mixed partial derivatives are equal (Clairaut's theorem satisfied)")
            else:
                st.warning("Mixed partial derivatives are not equal")

            # Gradient vector
            gradient = [fx, fy]
            st.write(f"**Gradient:** ∇f = ({fx}, {fy})")

        except Exception as e:
            st.error(f"Error: {str(e)}")


def transform_calculators():
    st.subheader("Fourier & Laplace Transform Calculators")

    transform_type = st.selectbox("Transform Type", ["Fourier Transform", "Laplace Transform"])

    if transform_type == "Fourier Transform":
        st.write("**Fourier Transform** (Symbolic)")

        function = st.text_input("Function f(t)", value="exp(-abs(t))")
        variable = st.text_input("Variable", value="t")

        if st.button("Fourier Transform"):
            try:
                t, w = symbols('t w', real=True)
                f = sp.sympify(function)

                # Fourier transform: F(w) = ∫ f(t) * exp(-i*w*t) dt from -∞ to ∞
                fourier_transform = integrate(f * sp.exp(-sp.I * w * t), (t, -oo, oo))

                st.success(f"F(ω) = ℱ[{function}] = {fourier_transform}")

                # Show formula
                st.latex(
                    f"F(\\omega) = \\int_{{-\\infty}}^{{\\infty}} {sp.latex(f)} \\cdot e^{{-i\\omega t}} \\, dt = {sp.latex(fourier_transform)}")

            except Exception as e:
                st.error(f"Error: Could not compute Fourier transform - {str(e)}")
                st.write("Note: Fourier transforms of general functions may not have closed-form solutions")

    elif transform_type == "Laplace Transform":
        st.write("**Laplace Transform** (Symbolic)")

        function = st.text_input("Function f(t)", value="exp(-a*t)", key="laplace_func")
        variable = st.text_input("Variable", value="t", key="laplace_var")

        if st.button("Laplace Transform"):
            try:
                t, s, a = symbols('t s a', positive=True)
                f = sp.sympify(function)

                # Laplace transform: F(s) = ∫ f(t) * exp(-s*t) dt from 0 to ∞
                laplace_transform = integrate(f * sp.exp(-s * t), (t, 0, oo))

                st.success(f"F(s) = ℒ[{function}] = {laplace_transform}")

                # Show formula
                st.latex(
                    f"F(s) = \\int_{{0}}^{{\\infty}} {sp.latex(f)} \\cdot e^{{-st}} \\, dt = {sp.latex(laplace_transform)}")

                # Common Laplace transforms table
                st.write("**Common Laplace Transforms:**")
                common_transforms = {
                    "1": "1/s",
                    "t": "1/s²",
                    "t^n": "n!/s^(n+1)",
                    "e^(at)": "1/(s-a)",
                    "sin(at)": "a/(s²+a²)",
                    "cos(at)": "s/(s²+a²)",
                    "t*e^(at)": "1/(s-a)²"
                }

                for orig, transform in common_transforms.items():
                    st.write(f"ℒ[{orig}] = {transform}")

            except Exception as e:
                st.error(f"Error: Could not compute Laplace transform - {str(e)}")
                st.write("Note: Laplace transforms of general functions may not have closed-form solutions")
