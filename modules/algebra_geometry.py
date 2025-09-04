import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import sympy as sp
import math
from sympy import symbols, expand, factor, simplify, solve, diff, integrate


def show_algebra_geometry_tools():
    st.header("📐 Algebra & Geometry Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Algebraic Expression Simplifier",
            "Quadratic Equation Solver",
            "Polynomial Calculator",
            "Linear Algebra Solver",
            "Coordinate Geometry Tools",
            "Geometry Shape Calculators",
            "Angle & Distance Calculator",
            "Vector Calculator",
            "Conic Sections Calculator"
        ]
    )

    if tool == "Algebraic Expression Simplifier":
        expression_simplifier()
    elif tool == "Quadratic Equation Solver":
        quadratic_solver()
    elif tool == "Polynomial Calculator":
        polynomial_calculator()
    elif tool == "Linear Algebra Solver":
        linear_algebra_solver()
    elif tool == "Coordinate Geometry Tools":
        coordinate_geometry()
    elif tool == "Geometry Shape Calculators":
        shape_calculators()
    elif tool == "Angle & Distance Calculator":
        angle_distance_calculator()
    elif tool == "Vector Calculator":
        vector_calculator()
    elif tool == "Conic Sections Calculator":
        conic_sections()


def expression_simplifier():
    st.subheader("Algebraic Expression Simplifier")

    operation = st.selectbox("Operation", ["Simplify", "Expand", "Factor"])
    expression = st.text_input("Enter Expression", value="(x+2)*(x-3)")

    if st.button("Process Expression"):
        try:
            x, y, z = symbols('x y z')
            expr = sp.sympify(expression)

            if operation == "Simplify":
                result = simplify(expr)
            elif operation == "Expand":
                result = expand(expr)
            elif operation == "Factor":
                result = factor(expr)

            st.success(f"Original: {expr}")
            st.success(f"{operation}: {result}")

            # Show step-by-step if possible
            if operation == "Expand":
                st.write("**Step-by-step expansion:**")
                st.latex(f"{sp.latex(expr)} = {sp.latex(result)}")

        except Exception as e:
            st.error(f"Error: {str(e)}")


def quadratic_solver():
    st.subheader("Quadratic Equation Solver")

    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Coefficient a", value=1.0)
    with col2:
        b = st.number_input("Coefficient b", value=-5.0)
    with col3:
        c = st.number_input("Coefficient c", value=6.0)

    if st.button("Solve & Analyze"):
        # Calculate discriminant
        discriminant = b ** 2 - 4 * a * c

        st.write(f"**Equation:** {a}x² + {b}x + {c} = 0")
        st.write(f"**Discriminant:** Δ = {discriminant}")

        # Solve equation
        if discriminant > 0:
            x1 = (-b + math.sqrt(discriminant)) / (2 * a)
            x2 = (-b - math.sqrt(discriminant)) / (2 * a)
            st.success(f"Two real roots:")
            st.success(f"x₁ = {x1:.4f}")
            st.success(f"x₂ = {x2:.4f}")
        elif discriminant == 0:
            x = -b / (2 * a)
            st.success(f"One real root: x = {x:.4f}")
        else:
            real_part = -b / (2 * a)
            imag_part = math.sqrt(-discriminant) / (2 * a)
            st.success(f"Two complex roots:")
            st.success(f"x₁ = {real_part:.4f} + {imag_part:.4f}i")
            st.success(f"x₂ = {real_part:.4f} - {imag_part:.4f}i")

        # Plot the parabola
        x = np.linspace(-10, 10, 1000)
        y = a * x ** 2 + b * x + c

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=f'{a}x² + {b}x + {c}'))
        fig.add_hline(y=0, line_dash="dash", line_color="red")
        fig.update_layout(
            title="Quadratic Function Graph",
            xaxis_title="x",
            yaxis_title="f(x)",
            grid=True
        )

        st.plotly_chart(fig, use_container_width=True)

        # Additional properties
        vertex_x = -b / (2 * a)
        vertex_y = a * vertex_x ** 2 + b * vertex_x + c

        st.write("**Properties:**")
        st.write(f"Vertex: ({vertex_x:.4f}, {vertex_y:.4f})")
        st.write(f"Axis of symmetry: x = {vertex_x:.4f}")
        st.write(f"Direction: {'Upward' if a > 0 else 'Downward'}")


def polynomial_calculator():
    st.subheader("Polynomial Calculator")

    degree = st.selectbox("Polynomial Degree", [2, 3, 4, 5])

    coefficients = []
    cols = st.columns(degree + 1)

    for i in range(degree + 1):
        with cols[i]:
            power = degree - i
            if power == 0:
                label = "Constant"
            elif power == 1:
                label = "x coefficient"
            else:
                label = f"x^{power} coefficient"

            coeff = st.number_input(label, value=1.0 if i == 0 else 0.0, key=f"coeff_{i}")
            coefficients.append(coeff)

    if st.button("Analyze Polynomial"):
        # Create polynomial expression
        x = symbols('x')
        poly = sum(coeff * x ** ((degree - i)) for i, coeff in enumerate(coefficients))

        st.write(f"**Polynomial:** {poly}")

        # Find roots
        try:
            roots = solve(poly, x)
            st.write("**Roots:**")
            for i, root in enumerate(roots):
                st.write(f"x₍{i + 1}₎ = {root}")
        except:
            st.write("**Roots:** Could not find analytical roots")

        # Plot polynomial
        x_vals = np.linspace(-10, 10, 1000)
        y_vals = sum(coeff * x_vals ** (degree - i) for i, coeff in enumerate(coefficients))

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name=str(poly)))
        fig.add_hline(y=0, line_dash="dash", line_color="red")
        fig.update_layout(
            title=f"Polynomial of Degree {degree}",
            xaxis_title="x",
            yaxis_title="P(x)",
            grid=True
        )

        st.plotly_chart(fig, use_container_width=True)


def linear_algebra_solver():
    st.subheader("Linear Algebra Solver")

    operation = st.selectbox("Operation", [
        "Matrix Operations",
        "System of Linear Equations",
        "Eigenvalues & Eigenvectors",
        "Matrix Determinant & Inverse"
    ])

    if operation == "Matrix Operations":
        matrix_operations()
    elif operation == "System of Linear Equations":
        linear_system_solver()
    elif operation == "Eigenvalues & Eigenvectors":
        eigen_calculator()
    elif operation == "Matrix Determinant & Inverse":
        matrix_properties()


def matrix_operations():
    st.write("**Matrix Operations**")

    size = st.selectbox("Matrix Size", ["2x2", "3x3"])
    n = 2 if size == "2x2" else 3

    col1, col2 = st.columns(2)

    with col1:
        st.write("Matrix A")
        matrix_a = []
        for i in range(n):
            row = []
            cols = st.columns(n)
            for j in range(n):
                with cols[j]:
                    val = st.number_input(f"A[{i + 1},{j + 1}]", value=1.0 if i == j else 0.0, key=f"a_{i}_{j}")
                    row.append(val)
            matrix_a.append(row)

    with col2:
        st.write("Matrix B")
        matrix_b = []
        for i in range(n):
            row = []
            cols = st.columns(n)
            for j in range(n):
                with cols[j]:
                    val = st.number_input(f"B[{i + 1},{j + 1}]", value=0.0, key=f"b_{i}_{j}")
                    row.append(val)
            matrix_b.append(row)

    operation = st.selectbox("Matrix Operation", ["Addition", "Subtraction", "Multiplication"])

    if st.button("Calculate"):
        A = np.array(matrix_a)
        B = np.array(matrix_b)

        if operation == "Addition":
            result = A + B
        elif operation == "Subtraction":
            result = A - B
        elif operation == "Multiplication":
            result = np.dot(A, B)

        st.write("**Result:**")
        st.write(result)


def coordinate_geometry():
    st.subheader("Coordinate Geometry Tools")

    tool = st.selectbox("Tool", [
        "Distance Between Points",
        "Midpoint Calculator",
        "Slope Calculator",
        "Line Equation",
        "Circle Equation"
    ])

    if tool == "Distance Between Points":
        col1, col2 = st.columns(2)

        with col1:
            st.write("Point 1")
            x1 = st.number_input("x₁", value=0.0)
            y1 = st.number_input("y₁", value=0.0)

        with col2:
            st.write("Point 2")
            x2 = st.number_input("x₂", value=3.0)
            y2 = st.number_input("y₂", value=4.0)

        if st.button("Calculate Distance"):
            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            st.success(f"Distance = {distance:.4f}")

            # Visualize points
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=[x1, x2], y=[y1, y2], mode='markers+lines+text',
                                     text=[f'({x1}, {y1})', f'({x2}, {y2})'],
                                     textposition="top center"))
            fig.update_layout(
                title="Points and Distance",
                xaxis_title="x",
                yaxis_title="y",
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)

    elif tool == "Line Equation":
        col1, col2 = st.columns(2)

        with col1:
            st.write("Point 1")
            x1 = st.number_input("x₁", value=0.0, key="line_x1")
            y1 = st.number_input("y₁", value=0.0, key="line_y1")

        with col2:
            st.write("Point 2")
            x2 = st.number_input("x₂", value=1.0, key="line_x2")
            y2 = st.number_input("y₂", value=2.0, key="line_y2")

        if st.button("Find Line Equation"):
            if x2 != x1:
                slope = (y2 - y1) / (x2 - x1)
                intercept = y1 - slope * x1

                st.success(f"Slope-intercept form: y = {slope:.4f}x + {intercept:.4f}")
                st.success(f"Slope: m = {slope:.4f}")
                st.success(f"Y-intercept: b = {intercept:.4f}")

                # Plot line
                x = np.linspace(min(x1, x2) - 2, max(x1, x2) + 2, 100)
                y = slope * x + intercept

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Line'))
                fig.add_trace(go.Scatter(x=[x1, x2], y=[y1, y2], mode='markers',
                                         name='Points'))
                fig.update_layout(
                    title="Line Through Two Points",
                    xaxis_title="x",
                    yaxis_title="y"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.success(f"Vertical line: x = {x1}")


def shape_calculators():
    st.subheader("Geometry Shape Calculators")

    shape = st.selectbox("Shape", [
        "Triangle", "Rectangle", "Circle", "Parallelogram",
        "Trapezoid", "Ellipse", "Regular Polygon"
    ])

    if shape == "Triangle":
        calculation = st.selectbox("Calculate", ["Area", "Perimeter", "All Properties"])

        col1, col2, col3 = st.columns(3)
        with col1:
            a = st.number_input("Side a", value=3.0, min_value=0.1)
        with col2:
            b = st.number_input("Side b", value=4.0, min_value=0.1)
        with col3:
            c = st.number_input("Side c", value=5.0, min_value=0.1)

        if st.button("Calculate Triangle"):
            # Check if valid triangle
            if a + b > c and b + c > a and a + c > b:
                # Perimeter
                perimeter = a + b + c

                # Area using Heron's formula
                s = perimeter / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))

                st.success(f"**Triangle Properties:**")
                st.success(f"Perimeter: {perimeter:.4f}")
                st.success(f"Area: {area:.4f}")

                # Check triangle type
                sides = sorted([a, b, c])
                if sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2:
                    triangle_type = "Right Triangle"
                elif a == b == c:
                    triangle_type = "Equilateral Triangle"
                elif a == b or b == c or a == c:
                    triangle_type = "Isosceles Triangle"
                else:
                    triangle_type = "Scalene Triangle"

                st.write(f"**Type:** {triangle_type}")

                # Calculate angles
                angle_A = math.degrees(math.acos((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
                angle_B = math.degrees(math.acos((a ** 2 + c ** 2 - b ** 2) / (2 * a * c)))
                angle_C = 180 - angle_A - angle_B

                st.write(f"**Angles:**")
                st.write(f"Angle A: {angle_A:.2f}°")
                st.write(f"Angle B: {angle_B:.2f}°")
                st.write(f"Angle C: {angle_C:.2f}°")

            else:
                st.error("Invalid triangle! The sum of any two sides must be greater than the third side.")

    elif shape == "Circle":
        measurement = st.selectbox("Given", ["Radius", "Diameter", "Circumference", "Area"])
        value = st.number_input("Value", value=5.0, min_value=0.1)

        if st.button("Calculate Circle"):
            if measurement == "Radius":
                r = value
            elif measurement == "Diameter":
                r = value / 2
            elif measurement == "Circumference":
                r = value / (2 * math.pi)
            elif measurement == "Area":
                r = math.sqrt(value / math.pi)

            diameter = 2 * r
            circumference = 2 * math.pi * r
            area = math.pi * r ** 2

            st.success(f"**Circle Properties:**")
            st.success(f"Radius: {r:.4f}")
            st.success(f"Diameter: {diameter:.4f}")
            st.success(f"Circumference: {circumference:.4f}")
            st.success(f"Area: {area:.4f}")


def vector_calculator():
    st.subheader("Vector Calculator")

    dimension = st.selectbox("Dimension", ["2D", "3D"])

    if dimension == "2D":
        col1, col2 = st.columns(2)

        with col1:
            st.write("Vector A")
            ax = st.number_input("A_x", value=3.0)
            ay = st.number_input("A_y", value=4.0)

        with col2:
            st.write("Vector B")
            bx = st.number_input("B_x", value=1.0)
            by = st.number_input("B_y", value=2.0)

        if st.button("Calculate Vectors"):
            # Vector operations
            a = np.array([ax, ay])
            b = np.array([bx, by])

            # Basic operations
            addition = a + b
            subtraction = a - b
            dot_product = np.dot(a, b)

            # Magnitudes
            mag_a = np.linalg.norm(a)
            mag_b = np.linalg.norm(b)

            # Angle between vectors
            cos_angle = dot_product / (mag_a * mag_b)
            angle = math.degrees(math.acos(np.clip(cos_angle, -1, 1)))

            st.write("**Results:**")
            st.write(f"Vector A: ({ax}, {ay})")
            st.write(f"Vector B: ({bx}, {by})")
            st.write(f"A + B: ({addition[0]:.4f}, {addition[1]:.4f})")
            st.write(f"A - B: ({subtraction[0]:.4f}, {subtraction[1]:.4f})")
            st.write(f"A · B: {dot_product:.4f}")
            st.write(f"|A|: {mag_a:.4f}")
            st.write(f"|B|: {mag_b:.4f}")
            st.write(f"Angle between A and B: {angle:.2f}°")

            # Visualize vectors
            fig = go.Figure()

            # Vector A
            fig.add_trace(go.Scatter(x=[0, ax], y=[0, ay], mode='lines+markers',
                                     name='Vector A', line=dict(color='red', width=3)))

            # Vector B
            fig.add_trace(go.Scatter(x=[0, bx], y=[0, by], mode='lines+markers',
                                     name='Vector B', line=dict(color='blue', width=3)))

            # Vector A + B
            fig.add_trace(go.Scatter(x=[0, addition[0]], y=[0, addition[1]],
                                     mode='lines+markers', name='A + B',
                                     line=dict(color='green', width=2, dash='dash')))

            fig.update_layout(
                title="Vector Visualization",
                xaxis_title="x",
                yaxis_title="y",
                showlegend=True
            )

            st.plotly_chart(fig, use_container_width=True)


def angle_distance_calculator():
    st.subheader("Angle & Distance Calculator")

    calculation = st.selectbox("Calculation Type", [
        "Angle Between Lines",
        "Distance Point to Line",
        "Distance Between Parallel Lines"
    ])

    if calculation == "Angle Between Lines":
        st.write("**Line 1: y = m₁x + b₁**")
        col1, col2 = st.columns(2)
        with col1:
            m1 = st.number_input("Slope m₁", value=1.0)
        with col2:
            b1 = st.number_input("Y-intercept b₁", value=0.0)

        st.write("**Line 2: y = m₂x + b₂**")
        col1, col2 = st.columns(2)
        with col1:
            m2 = st.number_input("Slope m₂", value=-1.0)
        with col2:
            b2 = st.number_input("Y-intercept b₂", value=2.0)

        if st.button("Calculate Angle"):
            if m1 * m2 != -1:  # Not perpendicular
                tan_angle = abs((m1 - m2) / (1 + m1 * m2))
                angle = math.degrees(math.atan(tan_angle))

                st.success(f"Angle between lines: {angle:.2f}°")

                # Plot lines
                x = np.linspace(-5, 5, 100)
                y1 = m1 * x + b1
                y2 = m2 * x + b2

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x, y=y1, mode='lines', name=f'y = {m1}x + {b1}'))
                fig.add_trace(go.Scatter(x=x, y=y2, mode='lines', name=f'y = {m2}x + {b2}'))

                fig.update_layout(
                    title="Lines and Angle",
                    xaxis_title="x",
                    yaxis_title="y"
                )

                st.plotly_chart(fig, use_container_width=True)
            else:
                st.success("Lines are perpendicular (90°)")


def conic_sections():
    st.subheader("Conic Sections Calculator")

    conic = st.selectbox("Conic Section", ["Circle", "Ellipse", "Parabola", "Hyperbola"])

    if conic == "Circle":
        st.write("**Circle: (x - h)² + (y - k)² = r²**")
        col1, col2, col3 = st.columns(3)

        with col1:
            h = st.number_input("Center x (h)", value=0.0)
        with col2:
            k = st.number_input("Center y (k)", value=0.0)
        with col3:
            r = st.number_input("Radius (r)", value=3.0, min_value=0.1)

        if st.button("Generate Circle"):
            st.success(f"Circle equation: (x - {h})² + (y - {k})² = {r}²")
            st.success(f"Center: ({h}, {k})")
            st.success(f"Radius: {r}")
            st.success(f"Area: {math.pi * r ** 2:.4f}")
            st.success(f"Circumference: {2 * math.pi * r:.4f}")

            # Plot circle
            theta = np.linspace(0, 2 * np.pi, 100)
            x = h + r * np.cos(theta)
            y = k + r * np.sin(theta)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Circle'))
            fig.add_trace(go.Scatter(x=[h], y=[k], mode='markers',
                                     marker=dict(size=8, color='red'), name='Center'))

            fig.update_layout(
                title=f"Circle with center ({h}, {k}) and radius {r}",
                xaxis_title="x",
                yaxis_title="y",
                xaxis=dict(scaleanchor="y", scaleratio=1)
            )

            st.plotly_chart(fig, use_container_width=True)

    elif conic == "Ellipse":
        st.write("**Ellipse: (x - h)²/a² + (y - k)²/b² = 1**")
        col1, col2 = st.columns(2)

        with col1:
            h = st.number_input("Center x (h)", value=0.0, key="ellipse_h")
            k = st.number_input("Center y (k)", value=0.0, key="ellipse_k")

        with col2:
            a = st.number_input("Semi-major axis (a)", value=4.0, min_value=0.1)
            b = st.number_input("Semi-minor axis (b)", value=2.0, min_value=0.1)

        if st.button("Generate Ellipse"):
            st.success(f"Ellipse equation: (x - {h})²/{a}² + (y - {k})²/{b}² = 1")
            st.success(f"Center: ({h}, {k})")
            st.success(f"Semi-major axis: {max(a, b)}")
            st.success(f"Semi-minor axis: {min(a, b)}")

            # Calculate eccentricity
            if a > b:
                c = math.sqrt(a ** 2 - b ** 2)
                eccentricity = c / a
            else:
                c = math.sqrt(b ** 2 - a ** 2)
                eccentricity = c / b

            st.success(f"Eccentricity: {eccentricity:.4f}")

            # Plot ellipse
            theta = np.linspace(0, 2 * np.pi, 100)
            x = h + a * np.cos(theta)
            y = k + b * np.sin(theta)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Ellipse'))
            fig.add_trace(go.Scatter(x=[h], y=[k], mode='markers',
                                     marker=dict(size=8, color='red'), name='Center'))

            fig.update_layout(
                title=f"Ellipse with center ({h}, {k})",
                xaxis_title="x",
                yaxis_title="y",
                xaxis=dict(scaleanchor="y", scaleratio=1)
            )

            st.plotly_chart(fig, use_container_width=True)


def linear_system_solver():
    st.write("**System of Linear Equations (2x2)**")
    st.write("Equation 1: a₁x + b₁y = c₁")
    st.write("Equation 2: a₂x + b₂y = c₂")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("Coefficients of x")
        a1 = st.number_input("a₁", value=2.0)
        a2 = st.number_input("a₂", value=1.0)

    with col2:
        st.write("Coefficients of y")
        b1 = st.number_input("b₁", value=3.0)
        b2 = st.number_input("b₂", value=1.0)

    with col3:
        st.write("Constants")
        c1 = st.number_input("c₁", value=7.0)
        c2 = st.number_input("c₂", value=3.0)

    if st.button("Solve System"):
        # Coefficient matrix
        A = np.array([[a1, b1], [a2, b2]])
        b = np.array([c1, c2])

        det_A = np.linalg.det(A)

        if abs(det_A) > 1e-10:  # System has unique solution
            solution = np.linalg.solve(A, b)
            x, y = solution

            st.success(f"**Unique Solution:**")
            st.success(f"x = {x:.4f}")
            st.success(f"y = {y:.4f}")

            # Verify solution
            eq1_check = a1 * x + b1 * y
            eq2_check = a2 * x + b2 * y

            st.write("**Verification:**")
            st.write(f"Equation 1: {a1}({x:.4f}) + {b1}({y:.4f}) = {eq1_check:.4f} ≈ {c1}")
            st.write(f"Equation 2: {a2}({x:.4f}) + {b2}({y:.4f}) = {eq2_check:.4f} ≈ {c2}")

        else:
            st.error("System has no unique solution (determinant = 0)")


def eigen_calculator():
    st.write("**Eigenvalues & Eigenvectors Calculator**")

    size = st.selectbox("Matrix Size", ["2x2", "3x3"])
    n = 2 if size == "2x2" else 3

    st.write("Enter matrix elements:")
    matrix = []
    for i in range(n):
        row = []
        cols = st.columns(n)
        for j in range(n):
            with cols[j]:
                val = st.number_input(f"[{i + 1},{j + 1}]", value=1.0 if i == j else 0.0, key=f"eigen_{i}_{j}")
                row.append(val)
        matrix.append(row)

    if st.button("Calculate Eigenvalues & Eigenvectors"):
        A = np.array(matrix)

        eigenvalues, eigenvectors = np.linalg.eig(A)

        st.write("**Matrix:**")
        st.write(A)

        st.write("**Eigenvalues:**")
        for i, val in enumerate(eigenvalues):
            if np.isreal(val):
                st.write(f"λ₍{i + 1}₎ = {val.real:.4f}")
            else:
                st.write(f"λ₍{i + 1}₎ = {val:.4f}")

        st.write("**Eigenvectors:**")
        for i, vec in enumerate(eigenvectors.T):
            st.write(f"v₍{i + 1}₎ = {vec}")


def matrix_properties():
    st.write("**Matrix Determinant & Inverse**")

    size = st.selectbox("Matrix Size", ["2x2", "3x3"], key="matrix_prop_size")
    n = 2 if size == "2x2" else 3

    st.write("Enter matrix elements:")
    matrix = []
    for i in range(n):
        row = []
        cols = st.columns(n)
        for j in range(n):
            with cols[j]:
                val = st.number_input(f"[{i + 1},{j + 1}]", value=1.0 if i == j else 0.0, key=f"prop_{i}_{j}")
                row.append(val)
        matrix.append(row)

    if st.button("Calculate Properties"):
        A = np.array(matrix)

        st.write("**Matrix:**")
        st.write(A)

        # Determinant
        det = np.linalg.det(A)
        st.write(f"**Determinant:** {det:.4f}")

        # Trace
        trace = np.trace(A)
        st.write(f"**Trace:** {trace:.4f}")

        # Rank
        rank = np.linalg.matrix_rank(A)
        st.write(f"**Rank:** {rank}")

        # Inverse
        if abs(det) > 1e-10:
            inv = np.linalg.inv(A)
            st.write("**Inverse Matrix:**")
            st.write(inv)
        else:
            st.write("**Inverse:** Matrix is singular (not invertible)")
