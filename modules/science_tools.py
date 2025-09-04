import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import math
from scipy import constants
import sympy as sp


def show_science_tools():
    st.header("🔬 Science Tools")

    category = st.selectbox(
        "Select Category:",
        [
            "⚛️ Physics Tools",
            "🧪 Chemistry Tools",
            "🌌 Astronomy Tools"
        ]
    )

    if category == "⚛️ Physics Tools":
        physics_tools()
    elif category == "🧪 Chemistry Tools":
        chemistry_tools()
    elif category == "🌌 Astronomy Tools":
        astronomy_tools()


def physics_tools():
    st.subheader("⚛️ Physics Tools")

    tool = st.selectbox(
        "Select Physics Tool:",
        [
            "Kinematics & Dynamics",
            "Force, Work & Energy",
            "Projectile Motion",
            "Optics Calculators",
            "Circuit Analysis",
            "Thermodynamics",
            "Wave & Frequency",
            "Quantum Physics",
            "Relativity Calculations"
        ]
    )

    if tool == "Kinematics & Dynamics":
        kinematics_dynamics()
    elif tool == "Force, Work & Energy":
        force_work_energy()
    elif tool == "Projectile Motion":
        projectile_motion()
    elif tool == "Optics Calculators":
        optics_calculators()
    elif tool == "Circuit Analysis":
        circuit_analysis()
    elif tool == "Thermodynamics":
        thermodynamics()
    elif tool == "Wave & Frequency":
        wave_frequency()
    elif tool == "Quantum Physics":
        quantum_physics()
    elif tool == "Relativity Calculations":
        relativity_calculations()


def kinematics_dynamics():
    st.subheader("Kinematics & Dynamics")

    calculation_type = st.selectbox("Calculation Type", [
        "Linear Motion (Constant Acceleration)",
        "Circular Motion",
        "Newton's Laws",
        "Momentum & Impulse"
    ])

    if calculation_type == "Linear Motion (Constant Acceleration)":
        st.write("**Kinematic Equations (Constant Acceleration)**")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Given Parameters:**")
            v0 = st.number_input("Initial velocity (m/s)", value=0.0)
            a = st.number_input("Acceleration (m/s²)", value=9.81)

        with col2:
            calc_for = st.selectbox("Calculate", [
                "Final velocity (given time)",
                "Displacement (given time)",
                "Time (given final velocity)",
                "Final velocity (given displacement)"
            ])

            if "time" in calc_for.lower() and "given" in calc_for.lower():
                if "given time" in calc_for:
                    t = st.number_input("Time (s)", value=2.0, min_value=0.0)
                elif "given final velocity" in calc_for:
                    v = st.number_input("Final velocity (m/s)", value=20.0)
                elif "given displacement" in calc_for:
                    s = st.number_input("Displacement (m)", value=20.0)
            else:
                if "given time" in calc_for:
                    t = st.number_input("Time (s)", value=2.0, min_value=0.0)
                elif "given displacement" in calc_for:
                    s = st.number_input("Displacement (m)", value=20.0)

        if st.button("Calculate"):
            if calc_for == "Final velocity (given time)":
                v = v0 + a * t
                st.success(f"Final velocity: {v:.4f} m/s")

                # Show equation used
                st.write("**Equation used:** v = v₀ + at")
                st.write(f"v = {v0} + {a} × {t} = {v:.4f} m/s")

            elif calc_for == "Displacement (given time)":
                s = v0 * t + 0.5 * a * t ** 2
                st.success(f"Displacement: {s:.4f} m")

                st.write("**Equation used:** s = v₀t + ½at²")
                st.write(f"s = {v0} × {t} + ½ × {a} × {t}² = {s:.4f} m")

            elif calc_for == "Time (given final velocity)":
                if a != 0:
                    t_calc = (v - v0) / a
                    st.success(f"Time: {t_calc:.4f} s")

                    st.write("**Equation used:** t = (v - v₀)/a")
                    st.write(f"t = ({v} - {v0})/{a} = {t_calc:.4f} s")
                else:
                    st.error("Acceleration cannot be zero for this calculation")

            elif calc_for == "Final velocity (given displacement)":
                discriminant = v0 ** 2 + 2 * a * s
                if discriminant >= 0:
                    v_calc = math.sqrt(discriminant)
                    st.success(f"Final velocity: {v_calc:.4f} m/s")

                    st.write("**Equation used:** v² = v₀² + 2as")
                    st.write(f"v = √({v0}² + 2 × {a} × {s}) = {v_calc:.4f} m/s")
                else:
                    st.error("No real solution (negative discriminant)")

            # Create motion graph
            if calc_for in ["Final velocity (given time)", "Displacement (given time)"]:
                time_range = np.linspace(0, t * 1.2, 100)
                velocity = v0 + a * time_range
                displacement = v0 * time_range + 0.5 * a * time_range ** 2
                acceleration_line = np.full_like(time_range, a)

                fig = make_subplots(
                    rows=3, cols=1,
                    subplot_titles=("Displacement vs Time", "Velocity vs Time", "Acceleration vs Time"),
                    vertical_spacing=0.1
                )

                fig.add_trace(go.Scatter(x=time_range, y=displacement, mode='lines', name='Displacement'), row=1, col=1)
                fig.add_trace(go.Scatter(x=time_range, y=velocity, mode='lines', name='Velocity'), row=2, col=1)
                fig.add_trace(go.Scatter(x=time_range, y=acceleration_line, mode='lines', name='Acceleration'), row=3,
                              col=1)

                fig.update_xaxes(title_text="Time (s)", row=3, col=1)
                fig.update_yaxes(title_text="Displacement (m)", row=1, col=1)
                fig.update_yaxes(title_text="Velocity (m/s)", row=2, col=1)
                fig.update_yaxes(title_text="Acceleration (m/s²)", row=3, col=1)

                fig.update_layout(height=800, showlegend=False, title="Motion Graphs")
                st.plotly_chart(fig, use_container_width=True)

    elif calculation_type == "Circular Motion":
        st.write("**Circular Motion Calculations**")

        col1, col2 = st.columns(2)

        with col1:
            radius = st.number_input("Radius (m)", value=2.0, min_value=0.1)
            parameter = st.selectbox("Given Parameter", [
                "Angular velocity (rad/s)",
                "Linear velocity (m/s)",
                "Period (s)",
                "Frequency (Hz)"
            ])

        with col2:
            if parameter == "Angular velocity (rad/s)":
                omega = st.number_input("Angular velocity (rad/s)", value=3.14, min_value=0.1)
            elif parameter == "Linear velocity (m/s)":
                v = st.number_input("Linear velocity (m/s)", value=6.28, min_value=0.1)
            elif parameter == "Period (s)":
                T = st.number_input("Period (s)", value=2.0, min_value=0.1)
            elif parameter == "Frequency (Hz)":
                f = st.number_input("Frequency (Hz)", value=0.5, min_value=0.1)

        if st.button("Calculate Circular Motion"):
            # Convert all to angular velocity first
            if parameter == "Angular velocity (rad/s)":
                omega_calc = omega
            elif parameter == "Linear velocity (m/s)":
                omega_calc = v / radius
            elif parameter == "Period (s)":
                omega_calc = 2 * math.pi / T
            elif parameter == "Frequency (Hz)":
                omega_calc = 2 * math.pi * f

            # Calculate all other quantities
            v_calc = omega_calc * radius
            T_calc = 2 * math.pi / omega_calc
            f_calc = 1 / T_calc
            centripetal_acc = omega_calc ** 2 * radius

            st.write("**Results:**")
            st.success(f"Angular velocity: {omega_calc:.4f} rad/s")
            st.success(f"Linear velocity: {v_calc:.4f} m/s")
            st.success(f"Period: {T_calc:.4f} s")
            st.success(f"Frequency: {f_calc:.4f} Hz")
            st.success(f"Centripetal acceleration: {centripetal_acc:.4f} m/s²")

            # Visualize circular motion
            theta = np.linspace(0, 4 * math.pi, 200)
            x = radius * np.cos(theta)
            y = radius * np.sin(theta)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Circular Path'))
            fig.add_trace(go.Scatter(x=[0], y=[0], mode='markers',
                                     marker=dict(size=8, color='red'), name='Center'))

            fig.update_layout(
                title="Circular Motion Path",
                xaxis_title="x (m)",
                yaxis_title="y (m)",
                xaxis=dict(scaleanchor="y", scaleratio=1)
            )

            st.plotly_chart(fig, use_container_width=True)


def force_work_energy():
    st.subheader("Force, Work & Energy")

    calculation_type = st.selectbox("Calculation Type", [
        "Force and Acceleration",
        "Work Calculation",
        "Kinetic Energy",
        "Potential Energy",
        "Conservation of Energy"
    ])

    if calculation_type == "Force and Acceleration":
        st.write("**Newton's Second Law: F = ma**")

        col1, col2 = st.columns(2)

        with col1:
            mass = st.number_input("Mass (kg)", value=10.0, min_value=0.1)
            calculation = st.selectbox("Calculate", ["Force (given acceleration)", "Acceleration (given force)"])

        with col2:
            if calculation == "Force (given acceleration)":
                acceleration = st.number_input("Acceleration (m/s²)", value=5.0)
            else:
                force = st.number_input("Force (N)", value=50.0)

        if st.button("Calculate"):
            if calculation == "Force (given acceleration)":
                force_calc = mass * acceleration
                st.success(f"Force: {force_calc:.4f} N")
                st.write(f"**Calculation:** F = ma = {mass} × {acceleration} = {force_calc:.4f} N")
            else:
                acceleration_calc = force / mass
                st.success(f"Acceleration: {acceleration_calc:.4f} m/s²")
                st.write(f"**Calculation:** a = F/m = {force} / {mass} = {acceleration_calc:.4f} m/s²")

    elif calculation_type == "Work Calculation":
        st.write("**Work: W = F·d·cos(θ)**")

        col1, col2 = st.columns(2)

        with col1:
            force = st.number_input("Force (N)", value=100.0, min_value=0.0)
            distance = st.number_input("Distance (m)", value=5.0, min_value=0.0)

        with col2:
            angle = st.number_input("Angle between force and displacement (degrees)", value=0.0, min_value=0.0,
                                    max_value=180.0)

        if st.button("Calculate Work"):
            angle_rad = math.radians(angle)
            work = force * distance * math.cos(angle_rad)

            st.success(f"Work done: {work:.4f} J")
            st.write(f"**Calculation:** W = F·d·cos(θ) = {force} × {distance} × cos({angle}°) = {work:.4f} J")

            # Show work components
            force_parallel = force * math.cos(angle_rad)
            force_perpendicular = force * math.sin(angle_rad)

            st.write("**Force Components:**")
            st.write(f"Force parallel to displacement: {force_parallel:.4f} N")
            st.write(f"Force perpendicular to displacement: {force_perpendicular:.4f} N")

    elif calculation_type == "Kinetic Energy":
        st.write("**Kinetic Energy: KE = ½mv²**")

        col1, col2 = st.columns(2)

        with col1:
            mass = st.number_input("Mass (kg)", value=2.0, min_value=0.1)
            calculation = st.selectbox("Calculate",
                                       ["Kinetic Energy (given velocity)", "Velocity (given kinetic energy)"])

        with col2:
            if calculation == "Kinetic Energy (given velocity)":
                velocity = st.number_input("Velocity (m/s)", value=10.0, min_value=0.0)
            else:
                ke = st.number_input("Kinetic Energy (J)", value=100.0, min_value=0.0)

        if st.button("Calculate"):
            if calculation == "Kinetic Energy (given velocity)":
                ke_calc = 0.5 * mass * velocity ** 2
                st.success(f"Kinetic Energy: {ke_calc:.4f} J")
                st.write(f"**Calculation:** KE = ½mv² = ½ × {mass} × {velocity}² = {ke_calc:.4f} J")
            else:
                velocity_calc = math.sqrt(2 * ke / mass)
                st.success(f"Velocity: {velocity_calc:.4f} m/s")
                st.write(f"**Calculation:** v = √(2KE/m) = √(2 × {ke} / {mass}) = {velocity_calc:.4f} m/s")

    elif calculation_type == "Potential Energy":
        st.write("**Gravitational Potential Energy: PE = mgh**")

        col1, col2 = st.columns(2)

        with col1:
            mass = st.number_input("Mass (kg)", value=5.0, min_value=0.1)
            g = st.number_input("Gravitational acceleration (m/s²)", value=9.81, min_value=0.1)

        with col2:
            calculation = st.selectbox("Calculate",
                                       ["Potential Energy (given height)", "Height (given potential energy)"])

            if calculation == "Potential Energy (given height)":
                height = st.number_input("Height (m)", value=10.0, min_value=0.0)
            else:
                pe = st.number_input("Potential Energy (J)", value=490.5, min_value=0.0)

        if st.button("Calculate"):
            if calculation == "Potential Energy (given height)":
                pe_calc = mass * g * height
                st.success(f"Potential Energy: {pe_calc:.4f} J")
                st.write(f"**Calculation:** PE = mgh = {mass} × {g} × {height} = {pe_calc:.4f} J")
            else:
                height_calc = pe / (mass * g)
                st.success(f"Height: {height_calc:.4f} m")
                st.write(f"**Calculation:** h = PE/(mg) = {pe} / ({mass} × {g}) = {height_calc:.4f} m")


def projectile_motion():
    st.subheader("Projectile Motion Calculator")

    col1, col2 = st.columns(2)

    with col1:
        v0 = st.number_input("Initial velocity (m/s)", value=20.0, min_value=0.1)
        angle = st.number_input("Launch angle (degrees)", value=45.0, min_value=0.0, max_value=90.0)
        h0 = st.number_input("Initial height (m)", value=0.0, min_value=0.0)

    with col2:
        g = st.number_input("Gravitational acceleration (m/s²)", value=9.81, min_value=0.1)
        air_resistance = st.checkbox("Include air resistance (simplified)", value=False)

        if air_resistance:
            drag_coeff = st.number_input("Drag coefficient", value=0.1, min_value=0.0, max_value=1.0)

    if st.button("Calculate Projectile Motion"):
        angle_rad = math.radians(angle)
        v0x = v0 * math.cos(angle_rad)
        v0y = v0 * math.sin(angle_rad)

        if not air_resistance:
            # Time of flight
            discriminant = v0y ** 2 + 2 * g * h0
            time_flight = (v0y + math.sqrt(discriminant)) / g

            # Maximum height
            max_height = h0 + v0y ** 2 / (2 * g)

            # Range
            range_x = v0x * time_flight

            # Time to reach maximum height
            time_max_height = v0y / g

            st.write("**Results:**")
            st.success(f"Time of flight: {time_flight:.4f} s")
            st.success(f"Maximum height: {max_height:.4f} m")
            st.success(f"Range: {range_x:.4f} m")
            st.success(f"Time to max height: {time_max_height:.4f} s")

            # Create trajectory
            t = np.linspace(0, time_flight, 100)
            x = v0x * t
            y = h0 + v0y * t - 0.5 * g * t ** 2

            # Velocity components
            vx = np.full_like(t, v0x)
            vy = v0y - g * t
            v_magnitude = np.sqrt(vx ** 2 + vy ** 2)

        else:
            # Simplified air resistance model
            dt = 0.01
            t = [0]
            x = [0]
            y = [h0]
            vx = [v0x]
            vy = [v0y]

            while y[-1] >= 0:
                # Current velocity magnitude
                v_mag = math.sqrt(vx[-1] ** 2 + vy[-1] ** 2)

                # Drag force components
                drag_x = -drag_coeff * v_mag * vx[-1]
                drag_y = -drag_coeff * v_mag * vy[-1]

                # Update velocities (assuming unit mass)
                vx_new = vx[-1] + drag_x * dt
                vy_new = vy[-1] + (-g + drag_y) * dt

                # Update positions
                x_new = x[-1] + vx[-1] * dt
                y_new = y[-1] + vy[-1] * dt

                t.append(t[-1] + dt)
                x.append(x_new)
                y.append(y_new)
                vx.append(vx_new)
                vy.append(vy_new)

            # Convert to numpy arrays
            t = np.array(t)
            x = np.array(x)
            y = np.array(y)
            vx = np.array(vx)
            vy = np.array(vy)
            v_magnitude = np.sqrt(vx ** 2 + vy ** 2)

            time_flight = t[-1]
            max_height = np.max(y)
            range_x = x[-1]

            st.write("**Results (with air resistance):**")
            st.success(f"Time of flight: {time_flight:.4f} s")
            st.success(f"Maximum height: {max_height:.4f} m")
            st.success(f"Range: {range_x:.4f} m")

        # Plot trajectory and velocity
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=("Trajectory", "Velocity Components", "Speed vs Time", "Height vs Time"),
            specs=[[{"colspan": 2}, None],
                   [{}, {}]]
        )

        # Trajectory
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Trajectory'), row=1, col=1)
        fig.add_trace(go.Scatter(x=[0], y=[h0], mode='markers', marker=dict(size=10, color='green'), name='Start'),
                      row=1, col=1)
        fig.add_trace(go.Scatter(x=[x[-1]], y=[0], mode='markers', marker=dict(size=10, color='red'), name='Landing'),
                      row=1, col=1)

        # Velocity components
        fig.add_trace(go.Scatter(x=t, y=vx, mode='lines', name='Vx'), row=2, col=1)
        fig.add_trace(go.Scatter(x=t, y=vy, mode='lines', name='Vy'), row=2, col=1)

        # Speed vs time
        fig.add_trace(go.Scatter(x=t, y=v_magnitude, mode='lines', name='Speed'), row=2, col=2)

        fig.update_xaxes(title_text="Horizontal Distance (m)", row=1, col=1)
        fig.update_yaxes(title_text="Height (m)", row=1, col=1)
        fig.update_xaxes(title_text="Time (s)", row=2, col=1)
        fig.update_yaxes(title_text="Velocity (m/s)", row=2, col=1)
        fig.update_xaxes(title_text="Time (s)", row=2, col=2)
        fig.update_yaxes(title_text="Speed (m/s)", row=2, col=2)

        fig.update_layout(height=600, showlegend=True, title="Projectile Motion Analysis")
        st.plotly_chart(fig, use_container_width=True)


def optics_calculators():
    st.subheader("Optics Calculators")

    optics_type = st.selectbox("Optics Type", [
        "Lens Formula",
        "Mirror Formula",
        "Snell's Law (Refraction)",
        "Critical Angle",
        "Optical Power"
    ])

    if optics_type == "Lens Formula":
        st.write("**Lens Formula: 1/f = 1/u + 1/v**")
        st.write("Sign convention: Real distances are positive, virtual distances are negative")

        col1, col2 = st.columns(2)

        with col1:
            calculation = st.selectbox("Calculate", [
                "Image distance (given object distance and focal length)",
                "Object distance (given image distance and focal length)",
                "Focal length (given object and image distances)"
            ])

        with col2:
            if "object distance and focal length" in calculation:
                u = st.number_input("Object distance (cm)", value=30.0)
                f = st.number_input("Focal length (cm)", value=15.0)
            elif "image distance and focal length" in calculation:
                v = st.number_input("Image distance (cm)", value=30.0)
                f = st.number_input("Focal length (cm)", value=15.0)
            else:  # focal length calculation
                u = st.number_input("Object distance (cm)", value=30.0)
                v = st.number_input("Image distance (cm)", value=30.0)

        if st.button("Calculate"):
            try:
                if "Image distance" in calculation:
                    if f != 0 and u != 0:
                        v_calc = 1 / (1 / f - 1 / u)
                        magnification = -v_calc / u

                        st.success(f"Image distance: {v_calc:.4f} cm")
                        st.success(f"Magnification: {magnification:.4f}")

                        # Image characteristics
                        if v_calc > 0:
                            st.write("**Image:** Real, on opposite side of lens")
                        else:
                            st.write("**Image:** Virtual, on same side as object")

                        if abs(magnification) > 1:
                            st.write("**Size:** Magnified")
                        elif abs(magnification) < 1:
                            st.write("**Size:** Diminished")
                        else:
                            st.write("**Size:** Same as object")

                        if magnification > 0:
                            st.write("**Orientation:** Erect")
                        else:
                            st.write("**Orientation:** Inverted")
                    else:
                        st.error("Focal length and object distance cannot be zero")

                elif "Object distance" in calculation:
                    if f != 0 and v != 0:
                        u_calc = 1 / (1 / f - 1 / v)
                        st.success(f"Object distance: {u_calc:.4f} cm")
                    else:
                        st.error("Focal length and image distance cannot be zero")

                else:  # focal length
                    if u != 0 and v != 0:
                        f_calc = 1 / (1 / u + 1 / v)
                        st.success(f"Focal length: {f_calc:.4f} cm")

                        if f_calc > 0:
                            st.write("**Lens type:** Converging (Convex)")
                        else:
                            st.write("**Lens type:** Diverging (Concave)")
                    else:
                        st.error("Object and image distances cannot be zero")

            except ZeroDivisionError:
                st.error("Division by zero encountered. Check your input values.")

    elif optics_type == "Snell's Law (Refraction)":
        st.write("**Snell's Law: n₁sin(θ₁) = n₂sin(θ₂)**")

        col1, col2 = st.columns(2)

        with col1:
            n1 = st.number_input("Refractive index of medium 1", value=1.0, min_value=1.0)
            n2 = st.number_input("Refractive index of medium 2", value=1.5, min_value=1.0)

        with col2:
            calculation = st.selectbox("Calculate", [
                "Angle of refraction (given angle of incidence)",
                "Angle of incidence (given angle of refraction)"
            ])

            if "given angle of incidence" in calculation:
                theta1 = st.number_input("Angle of incidence (degrees)", value=30.0, min_value=0.0, max_value=90.0)
            else:
                theta2 = st.number_input("Angle of refraction (degrees)", value=19.47, min_value=0.0, max_value=90.0)

        if st.button("Calculate"):
            if "Angle of refraction" in calculation:
                theta1_rad = math.radians(theta1)
                sin_theta2 = (n1 * math.sin(theta1_rad)) / n2

                if abs(sin_theta2) <= 1:
                    theta2_rad = math.asin(sin_theta2)
                    theta2_deg = math.degrees(theta2_rad)

                    st.success(f"Angle of refraction: {theta2_deg:.4f}°")

                    # Check for total internal reflection condition
                    critical_angle = math.degrees(math.asin(n2 / n1)) if n1 > n2 else None
                    if critical_angle:
                        st.write(f"**Critical angle:** {critical_angle:.4f}°")
                        if theta1 > critical_angle:
                            st.warning("Total internal reflection occurs!")
                else:
                    st.error("Total internal reflection occurs - no refracted ray")

            else:  # Calculate angle of incidence
                theta2_rad = math.radians(theta2)
                sin_theta1 = (n2 * math.sin(theta2_rad)) / n1

                if abs(sin_theta1) <= 1:
                    theta1_rad = math.asin(sin_theta1)
                    theta1_deg = math.degrees(theta1_rad)

                    st.success(f"Angle of incidence: {theta1_deg:.4f}°")
                else:
                    st.error("Invalid configuration - no solution exists")


def chemistry_tools():
    st.subheader("🧪 Chemistry Tools")

    tool = st.selectbox(
        "Select Chemistry Tool:",
        [
            "Molecular Weight Calculator",
            "Stoichiometry Calculator",
            "Molarity & Normality",
            "pH & pOH Calculator",
            "Gas Laws Calculator",
            "Periodic Table Tool",
            "Chemical Equation Balancer",
            "Thermochemistry"
        ]
    )

    if tool == "Molecular Weight Calculator":
        molecular_weight_calculator()
    elif tool == "Stoichiometry Calculator":
        stoichiometry_calculator()
    elif tool == "Molarity & Normality":
        molarity_normality()
    elif tool == "pH & pOH Calculator":
        ph_poh_calculator()
    elif tool == "Gas Laws Calculator":
        gas_laws_calculator()
    elif tool == "Periodic Table Tool":
        periodic_table_tool()
    elif tool == "Chemical Equation Balancer":
        equation_balancer()
    elif tool == "Thermochemistry":
        thermochemistry()


def molecular_weight_calculator():
    st.write("**Molecular Weight Calculator**")

    # Common atomic weights
    atomic_weights = {
        'H': 1.008, 'He': 4.003, 'Li': 6.941, 'Be': 9.012, 'B': 10.811, 'C': 12.011,
        'N': 14.007, 'O': 15.999, 'F': 18.998, 'Ne': 20.180, 'Na': 22.990, 'Mg': 24.305,
        'Al': 26.982, 'Si': 28.086, 'P': 30.974, 'S': 32.065, 'Cl': 35.453, 'Ar': 39.948,
        'K': 39.098, 'Ca': 40.078, 'Fe': 55.845, 'Cu': 63.546, 'Zn': 65.38, 'Br': 79.904,
        'I': 126.90, 'Ag': 107.87, 'Au': 196.97
    }

    st.write("**Enter molecular formula (e.g., H2O, CaCO3, C6H12O6):**")
    formula = st.text_input("Molecular Formula", value="H2O")

    if st.button("Calculate Molecular Weight"):
        try:
            molecular_weight = 0
            composition = {}

            # Simple parser for molecular formulas
            i = 0
            while i < len(formula):
                if formula[i].isupper():
                    element = formula[i]
                    i += 1

                    # Check for lowercase letter (two-letter element)
                    if i < len(formula) and formula[i].islower():
                        element += formula[i]
                        i += 1

                    # Check for number
                    num_str = ""
                    while i < len(formula) and formula[i].isdigit():
                        num_str += formula[i]
                        i += 1

                    count = int(num_str) if num_str else 1

                    if element in atomic_weights:
                        if element in composition:
                            composition[element] += count
                        else:
                            composition[element] = count
                        molecular_weight += atomic_weights[element] * count
                    else:
                        st.error(f"Element '{element}' not found in database")
                        return
                else:
                    i += 1

            st.success(f"**Molecular Weight of {formula}: {molecular_weight:.3f} g/mol**")

            st.write("**Composition:**")
            for element, count in composition.items():
                mass_contribution = atomic_weights[element] * count
                percentage = (mass_contribution / molecular_weight) * 100
                st.write(f"{element}: {count} atom(s), {mass_contribution:.3f} g/mol ({percentage:.2f}%)")

            # Create pie chart of composition
            if len(composition) > 1:
                masses = [atomic_weights[element] * count for element, count in composition.items()]
                labels = list(composition.keys())

                fig = go.Figure(data=[go.Pie(labels=labels, values=masses)])
                fig.update_layout(title=f"Mass Composition of {formula}")
                st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Error parsing formula: {str(e)}")


def gas_laws_calculator():
    st.write("**Gas Laws Calculator**")

    law = st.selectbox("Select Gas Law", [
        "Ideal Gas Law (PV = nRT)",
        "Boyle's Law (P₁V₁ = P₂V₂)",
        "Charles's Law (V₁/T₁ = V₂/T₂)",
        "Gay-Lussac's Law (P₁/T₁ = P₂/T₂)",
        "Combined Gas Law"
    ])

    if law == "Ideal Gas Law (PV = nRT)":
        st.write("**Ideal Gas Law: PV = nRT**")
        st.write("R = 0.08206 L·atm/(mol·K) = 8.314 J/(mol·K)")

        col1, col2 = st.columns(2)

        with col1:
            calculation = st.selectbox("Calculate", ["Pressure", "Volume", "Moles", "Temperature"])
            R_units = st.selectbox("R constant", [
                "0.08206 L·atm/(mol·K)",
                "8.314 J/(mol·K)",
                "62.36 L·mmHg/(mol·K)"
            ])

        with col2:
            if calculation != "Pressure":
                if "atm" in R_units:
                    P = st.number_input("Pressure (atm)", value=1.0, min_value=0.001)
                elif "mmHg" in R_units:
                    P = st.number_input("Pressure (mmHg)", value=760.0, min_value=0.001)
                else:
                    P = st.number_input("Pressure (Pa)", value=101325.0, min_value=0.001)

            if calculation != "Volume":
                V = st.number_input("Volume (L)", value=22.4, min_value=0.001)

            if calculation != "Moles":
                n = st.number_input("Moles (mol)", value=1.0, min_value=0.001)

            if calculation != "Temperature":
                T = st.number_input("Temperature (K)", value=273.15, min_value=0.001)

        # Set R value based on units
        if "0.08206" in R_units:
            R = 0.08206
        elif "8.314" in R_units:
            R = 8.314
        else:
            R = 62.36

        if st.button("Calculate"):
            if calculation == "Pressure":
                P_calc = (n * R * T) / V
                st.success(f"Pressure: {P_calc:.6f} {R_units.split('·')[1].split('/')[0]}")
            elif calculation == "Volume":
                V_calc = (n * R * T) / P
                st.success(f"Volume: {V_calc:.6f} L")
            elif calculation == "Moles":
                n_calc = (P * V) / (R * T)
                st.success(f"Moles: {n_calc:.6f} mol")
            elif calculation == "Temperature":
                T_calc = (P * V) / (n * R)
                T_celsius = T_calc - 273.15
                st.success(f"Temperature: {T_calc:.6f} K ({T_celsius:.6f} °C)")

    elif law == "Boyle's Law (P₁V₁ = P₂V₂)":
        st.write("**Boyle's Law: P₁V₁ = P₂V₂ (constant temperature and moles)**")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Initial State**")
            P1 = st.number_input("Initial Pressure (atm)", value=2.0, min_value=0.001)
            V1 = st.number_input("Initial Volume (L)", value=5.0, min_value=0.001)

        with col2:
            st.write("**Final State**")
            calculation = st.selectbox("Calculate", ["Final Pressure", "Final Volume"])

            if calculation == "Final Pressure":
                V2 = st.number_input("Final Volume (L)", value=10.0, min_value=0.001)
            else:
                P2 = st.number_input("Final Pressure (atm)", value=1.0, min_value=0.001)

        if st.button("Calculate"):
            if calculation == "Final Pressure":
                P2_calc = (P1 * V1) / V2
                st.success(f"Final Pressure: {P2_calc:.6f} atm")
            else:
                V2_calc = (P1 * V1) / P2
                st.success(f"Final Volume: {V2_calc:.6f} L")

            st.write(
                f"**Verification:** P₁V₁ = {P1 * V1:.6f}, P₂V₂ = {P2_calc * V2 if calculation == 'Final Pressure' else P2 * V2_calc:.6f}")


def ph_poh_calculator():
    st.write("**pH & pOH Calculator**")
    st.write("pH + pOH = 14 (at 25°C)")
    st.write("pH = -log[H⁺], pOH = -log[OH⁻]")

    calculation_type = st.selectbox("Calculate from", [
        "H⁺ concentration",
        "OH⁻ concentration",
        "pH value",
        "pOH value"
    ])

    col1, col2 = st.columns(2)

    with col1:
        if calculation_type == "H⁺ concentration":
            h_conc = st.number_input("H⁺ concentration (M)", value=1e-7, format="%.2e", min_value=1e-14, max_value=1.0)
        elif calculation_type == "OH⁻ concentration":
            oh_conc = st.number_input("OH⁻ concentration (M)", value=1e-7, format="%.2e", min_value=1e-14,
                                      max_value=1.0)
        elif calculation_type == "pH value":
            ph_value = st.number_input("pH", value=7.0, min_value=0.0, max_value=14.0)
        else:
            poh_value = st.number_input("pOH", value=7.0, min_value=0.0, max_value=14.0)

    with col2:
        temperature = st.number_input("Temperature (°C)", value=25.0, min_value=0.0, max_value=100.0)

        # Kw varies with temperature (simplified)
        if temperature == 25.0:
            Kw = 1e-14
        else:
            # Rough approximation for Kw at different temperatures
            Kw = 1e-14 * (10 ** ((temperature - 25) * 0.017))

    if st.button("Calculate"):
        if calculation_type == "H⁺ concentration":
            ph = -math.log10(h_conc)
            oh_conc_calc = Kw / h_conc
            poh = -math.log10(oh_conc_calc)

        elif calculation_type == "OH⁻ concentration":
            poh = -math.log10(oh_conc)
            h_conc_calc = Kw / oh_conc
            ph = -math.log10(h_conc_calc)
            h_conc = h_conc_calc

        elif calculation_type == "pH value":
            ph = ph_value
            h_conc = 10 ** (-ph)
            poh = 14 - ph  # Simplified for 25°C
            oh_conc_calc = 10 ** (-poh)
            oh_conc = oh_conc_calc

        else:  # pOH value
            poh = poh_value
            oh_conc = 10 ** (-poh)
            ph = 14 - poh  # Simplified for 25°C
            h_conc = 10 ** (-ph)

        st.write("**Results:**")
        st.success(f"pH: {ph:.3f}")
        st.success(f"pOH: {poh:.3f}")
        st.success(f"[H⁺]: {h_conc:.3e} M")
        st.success(f"[OH⁻]: {oh_conc:.3e} M")

        # Solution classification
        if ph < 7:
            classification = "Acidic"
            color = "red"
        elif ph > 7:
            classification = "Basic"
            color = "blue"
        else:
            classification = "Neutral"
            color = "green"

        st.write(f"**Solution is:** <span style='color:{color}'>{classification}</span>", unsafe_allow_html=True)

        # pH scale visualization
        fig = go.Figure()

        # pH scale
        ph_scale = np.linspace(0, 14, 100)
        colors = ['red' if x < 7 else 'green' if x == 7 else 'blue' for x in ph_scale]

        fig.add_trace(go.Scatter(
            x=ph_scale,
            y=np.ones_like(ph_scale),
            mode='markers',
            marker=dict(
                color=ph_scale,
                colorscale=[[0, 'red'], [0.5, 'yellow'], [1, 'blue']],
                size=10,
                showscale=True,
                colorbar=dict(title="pH Scale")
            ),
            name='pH Scale'
        ))

        # Mark current pH
        fig.add_trace(go.Scatter(
            x=[ph],
            y=[1],
            mode='markers',
            marker=dict(size=15, color='black', symbol='diamond'),
            name=f'Your solution (pH {ph:.2f})'
        ))

        fig.update_layout(
            title="pH Scale",
            xaxis_title="pH",
            yaxis=dict(showticklabels=False, range=[0.5, 1.5]),
            height=300
        )

        st.plotly_chart(fig, use_container_width=True)


def periodic_table_tool():
    st.write("**Periodic Table Information Tool**")

    # Common elements data
    elements_data = {
        'H': {'name': 'Hydrogen', 'atomic_number': 1, 'atomic_weight': 1.008, 'group': 1, 'period': 1},
        'He': {'name': 'Helium', 'atomic_number': 2, 'atomic_weight': 4.003, 'group': 18, 'period': 1},
        'Li': {'name': 'Lithium', 'atomic_number': 3, 'atomic_weight': 6.941, 'group': 1, 'period': 2},
        'Be': {'name': 'Beryllium', 'atomic_number': 4, 'atomic_weight': 9.012, 'group': 2, 'period': 2},
        'B': {'name': 'Boron', 'atomic_number': 5, 'atomic_weight': 10.811, 'group': 13, 'period': 2},
        'C': {'name': 'Carbon', 'atomic_number': 6, 'atomic_weight': 12.011, 'group': 14, 'period': 2},
        'N': {'name': 'Nitrogen', 'atomic_number': 7, 'atomic_weight': 14.007, 'group': 15, 'period': 2},
        'O': {'name': 'Oxygen', 'atomic_number': 8, 'atomic_weight': 15.999, 'group': 16, 'period': 2},
        'F': {'name': 'Fluorine', 'atomic_number': 9, 'atomic_weight': 18.998, 'group': 17, 'period': 2},
        'Ne': {'name': 'Neon', 'atomic_number': 10, 'atomic_weight': 20.180, 'group': 18, 'period': 2},
        'Na': {'name': 'Sodium', 'atomic_number': 11, 'atomic_weight': 22.990, 'group': 1, 'period': 3},
        'Mg': {'name': 'Magnesium', 'atomic_number': 12, 'atomic_weight': 24.305, 'group': 2, 'period': 3},
        'Al': {'name': 'Aluminum', 'atomic_number': 13, 'atomic_weight': 26.982, 'group': 13, 'period': 3},
        'Si': {'name': 'Silicon', 'atomic_number': 14, 'atomic_weight': 28.086, 'group': 14, 'period': 3},
        'P': {'name': 'Phosphorus', 'atomic_number': 15, 'atomic_weight': 30.974, 'group': 15, 'period': 3},
        'S': {'name': 'Sulfur', 'atomic_number': 16, 'atomic_weight': 32.065, 'group': 16, 'period': 3},
        'Cl': {'name': 'Chlorine', 'atomic_number': 17, 'atomic_weight': 35.453, 'group': 17, 'period': 3},
        'Ar': {'name': 'Argon', 'atomic_number': 18, 'atomic_weight': 39.948, 'group': 18, 'period': 3},
        'K': {'name': 'Potassium', 'atomic_number': 19, 'atomic_weight': 39.098, 'group': 1, 'period': 4},
        'Ca': {'name': 'Calcium', 'atomic_number': 20, 'atomic_weight': 40.078, 'group': 2, 'period': 4},
        'Fe': {'name': 'Iron', 'atomic_number': 26, 'atomic_weight': 55.845, 'group': 8, 'period': 4},
        'Cu': {'name': 'Copper', 'atomic_number': 29, 'atomic_weight': 63.546, 'group': 11, 'period': 4},
        'Zn': {'name': 'Zinc', 'atomic_number': 30, 'atomic_weight': 65.38, 'group': 12, 'period': 4},
        'Br': {'name': 'Bromine', 'atomic_number': 35, 'atomic_weight': 79.904, 'group': 17, 'period': 4},
        'Ag': {'name': 'Silver', 'atomic_number': 47, 'atomic_weight': 107.87, 'group': 11, 'period': 5},
        'I': {'name': 'Iodine', 'atomic_number': 53, 'atomic_weight': 126.90, 'group': 17, 'period': 5},
        'Au': {'name': 'Gold', 'atomic_number': 79, 'atomic_weight': 196.97, 'group': 11, 'period': 6}
    }

    element_symbol = st.selectbox("Select Element", list(elements_data.keys()))

    if st.button("Get Element Information"):
        element_info = elements_data[element_symbol]

        st.write(f"**Element: {element_info['name']} ({element_symbol})**")
        st.write(f"**Atomic Number:** {element_info['atomic_number']}")
        st.write(f"**Atomic Weight:** {element_info['atomic_weight']} g/mol")
        st.write(f"**Group:** {element_info['group']}")
        st.write(f"**Period:** {element_info['period']}")

        # Electron configuration (simplified)
        atomic_number = element_info['atomic_number']
        electron_config = get_electron_configuration(atomic_number)
        st.write(f"**Electron Configuration:** {electron_config}")

        # Some chemical properties
        if element_info['group'] == 1 and element_symbol != 'H':
            st.write("**Chemical Properties:** Alkali metal, highly reactive, forms +1 ions")
        elif element_info['group'] == 2:
            st.write("**Chemical Properties:** Alkaline earth metal, forms +2 ions")
        elif element_info['group'] == 17:
            st.write("**Chemical Properties:** Halogen, highly reactive non-metal, forms -1 ions")
        elif element_info['group'] == 18:
            st.write("**Chemical Properties:** Noble gas, chemically inert")


def get_electron_configuration(atomic_number):
    """Simplified electron configuration generator"""
    orbitals = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p']
    max_electrons = [2, 2, 6, 2, 6, 2, 10, 6, 2, 10, 6, 2, 14, 10, 6]

    config = []
    remaining_electrons = atomic_number

    for orbital, max_e in zip(orbitals, max_electrons):
        if remaining_electrons <= 0:
            break

        electrons_in_orbital = min(remaining_electrons, max_e)
        config.append(f"{orbital}{electrons_in_orbital}")
        remaining_electrons -= electrons_in_orbital

    return " ".join(config)


def astronomy_tools():
    st.subheader("🌌 Astronomy Tools")

    tool = st.selectbox(
        "Select Astronomy Tool:",
        [
            "Planetary Distances",
            "Stellar Calculations",
            "Orbital Mechanics",
            "Cosmic Distances",
            "Time & Coordinates"
        ]
    )

    if tool == "Planetary Distances":
        planetary_distances()
    elif tool == "Stellar Calculations":
        stellar_calculations()
    elif tool == "Orbital Mechanics":
        orbital_mechanics()
    elif tool == "Cosmic Distances":
        cosmic_distances()
    elif tool == "Time & Coordinates":
        time_coordinates()


def planetary_distances():
    st.write("**Planetary Distance Calculator**")

    # Planet data (average distances from Sun in AU)
    planets = {
        'Mercury': 0.387,
        'Venus': 0.723,
        'Earth': 1.000,
        'Mars': 1.524,
        'Jupiter': 5.203,
        'Saturn': 9.537,
        'Uranus': 19.191,
        'Neptune': 30.069
    }

    col1, col2 = st.columns(2)

    with col1:
        planet1 = st.selectbox("Planet 1", list(planets.keys()), index=2)  # Earth
        planet2 = st.selectbox("Planet 2", list(planets.keys()), index=3)  # Mars

    with col2:
        unit = st.selectbox("Distance Unit", ["AU", "km", "miles", "light-minutes"])

    if st.button("Calculate Distance"):
        dist_au = abs(planets[planet1] - planets[planet2])

        # Convert to requested unit
        if unit == "AU":
            distance = dist_au
            unit_str = "AU"
        elif unit == "km":
            distance = dist_au * 149597870.7  # 1 AU in km
            unit_str = "km"
        elif unit == "miles":
            distance = dist_au * 92955807.3  # 1 AU in miles
            unit_str = "miles"
        elif unit == "light-minutes":
            distance = dist_au * 8.317  # 1 AU in light-minutes
            unit_str = "light-minutes"

        st.success(f"Distance between {planet1} and {planet2}: {distance:.2e} {unit_str}")

        # Show orbital positions
        fig = go.Figure()

        # Draw orbits
        for planet, dist in planets.items():
            theta = np.linspace(0, 2 * np.pi, 100)
            x = dist * np.cos(theta)
            y = dist * np.sin(theta)

            color = 'red' if planet in [planet1, planet2] else 'lightblue'
            width = 3 if planet in [planet1, planet2] else 1

            fig.add_trace(go.Scatter(x=x, y=y, mode='lines',
                                     name=f'{planet} orbit',
                                     line=dict(color=color, width=width)))

        # Mark selected planets
        fig.add_trace(go.Scatter(x=[planets[planet1]], y=[0], mode='markers',
                                 marker=dict(size=10, color='red'), name=planet1))
        fig.add_trace(go.Scatter(x=[planets[planet2]], y=[0], mode='markers',
                                 marker=dict(size=10, color='blue'), name=planet2))

        # Sun
        fig.add_trace(go.Scatter(x=[0], y=[0], mode='markers',
                                 marker=dict(size=15, color='yellow'), name='Sun'))

        fig.update_layout(
            title="Solar System Overview",
            xaxis_title="Distance (AU)",
            yaxis_title="Distance (AU)",
            xaxis=dict(scaleanchor="y", scaleratio=1)
        )

        st.plotly_chart(fig, use_container_width=True)


def stellar_calculations():
    st.write("**Stellar Property Calculator**")

    calculation = st.selectbox("Calculation Type", [
        "Apparent vs Absolute Magnitude",
        "Luminosity from Magnitude",
        "Stellar Distance (Parallax)",
        "Blackbody Temperature",
        "Main Sequence Lifetime"
    ])

    if calculation == "Apparent vs Absolute Magnitude":
        st.write("**Distance Modulus: m - M = 5 log(d) - 5**")

        col1, col2 = st.columns(2)

        with col1:
            calc_type = st.selectbox("Calculate", [
                "Distance (given magnitudes)",
                "Absolute magnitude (given apparent magnitude and distance)",
                "Apparent magnitude (given absolute magnitude and distance)"
            ])

        with col2:
            if "given magnitudes" in calc_type:
                m = st.number_input("Apparent magnitude", value=5.0)
                M = st.number_input("Absolute magnitude", value=0.0)
            elif "given apparent magnitude" in calc_type:
                m = st.number_input("Apparent magnitude", value=5.0)
                d = st.number_input("Distance (parsecs)", value=100.0, min_value=0.1)
            else:  # given absolute magnitude
                M = st.number_input("Absolute magnitude", value=0.0)
                d = st.number_input("Distance (parsecs)", value=100.0, min_value=0.1)

        if st.button("Calculate"):
            if "Distance" in calc_type:
                distance_modulus = m - M
                d_calc = 10 ** ((distance_modulus + 5) / 5)
                st.success(f"Distance: {d_calc:.2f} parsecs ({d_calc * 3.26:.2f} light-years)")

            elif "Absolute magnitude" in calc_type:
                M_calc = m - 5 * math.log10(d) + 5
                st.success(f"Absolute magnitude: {M_calc:.2f}")

            else:  # Apparent magnitude
                m_calc = M + 5 * math.log10(d) - 5
                st.success(f"Apparent magnitude: {m_calc:.2f}")

    elif calculation == "Blackbody Temperature":
        st.write("**Wien's Displacement Law: λₘₐₓ = b/T**")
        st.write("b = 2.898 × 10⁻³ m·K")

        col1, col2 = st.columns(2)

        with col1:
            calc_type = st.selectbox("Calculate", [
                "Temperature (given peak wavelength)",
                "Peak wavelength (given temperature)"
            ])

        with col2:
            if "Temperature" in calc_type:
                wavelength = st.number_input("Peak wavelength (nm)", value=500.0, min_value=1.0)
            else:
                temperature = st.number_input("Temperature (K)", value=5778.0, min_value=1.0)

        if st.button("Calculate"):
            wien_constant = 2.898e-3  # m·K

            if "Temperature" in calc_type:
                wavelength_m = wavelength * 1e-9  # Convert nm to m
                T_calc = wien_constant / wavelength_m
                st.success(f"Temperature: {T_calc:.0f} K ({T_calc - 273.15:.0f} °C)")

                # Classify star type
                if T_calc > 30000:
                    star_type = "O-type (Blue)"
                elif T_calc > 10000:
                    star_type = "B-type (Blue-white)"
                elif T_calc > 7500:
                    star_type = "A-type (White)"
                elif T_calc > 6000:
                    star_type = "F-type (Yellow-white)"
                elif T_calc > 5200:
                    star_type = "G-type (Yellow)"
                elif T_calc > 3700:
                    star_type = "K-type (Orange)"
                else:
                    star_type = "M-type (Red)"

                st.write(f"**Stellar Classification:** {star_type}")

            else:
                wavelength_calc = wien_constant / temperature
                wavelength_nm = wavelength_calc * 1e9  # Convert m to nm
                st.success(f"Peak wavelength: {wavelength_nm:.1f} nm")

                # Color classification
                if wavelength_nm < 380:
                    color = "Ultraviolet"
                elif wavelength_nm < 450:
                    color = "Violet"
                elif wavelength_nm < 495:
                    color = "Blue"
                elif wavelength_nm < 570:
                    color = "Green"
                elif wavelength_nm < 590:
                    color = "Yellow"
                elif wavelength_nm < 620:
                    color = "Orange"
                elif wavelength_nm < 750:
                    color = "Red"
                else:
                    color = "Infrared"

                st.write(f"**Peak emission color:** {color}")


def thermodynamics():
    st.write("**Thermodynamics Calculators**")

    calc_type = st.selectbox("Calculation Type", [
        "Ideal Gas Law",
        "Heat Transfer",
        "Thermal Expansion",
        "Heat Engines",
        "Phase Changes"
    ])

    if calc_type == "Heat Transfer":
        st.write("**Heat Transfer: Q = mcΔT**")

        col1, col2 = st.columns(2)

        with col1:
            mass = st.number_input("Mass (kg)", value=2.0, min_value=0.001)
            specific_heat = st.number_input("Specific heat capacity (J/kg·K)", value=4186.0, min_value=1.0)

        with col2:
            calculation = st.selectbox("Calculate", [
                "Heat (given temperature change)",
                "Temperature change (given heat)",
                "Mass (given heat and temperature change)"
            ])

            if "temperature change" in calculation.lower() and "given" in calculation:
                if "given temperature change" in calculation:
                    temp_change = st.number_input("Temperature change (K or °C)", value=10.0)
                else:
                    heat = st.number_input("Heat (J)", value=83720.0)
            else:
                if "given heat" in calculation:
                    heat = st.number_input("Heat (J)", value=83720.0)
                    temp_change = st.number_input("Temperature change (K or °C)", value=10.0)

        if st.button("Calculate"):
            if "Heat (given" in calculation:
                Q = mass * specific_heat * temp_change
                st.success(f"Heat transferred: {Q:.2f} J ({Q / 1000:.2f} kJ)")

            elif "Temperature change" in calculation:
                delta_T = heat / (mass * specific_heat)
                st.success(f"Temperature change: {delta_T:.2f} K (or °C)")

            elif "Mass" in calculation:
                mass_calc = heat / (specific_heat * temp_change)
                st.success(f"Mass: {mass_calc:.3f} kg")

            st.write(f"**Formula used:** Q = mcΔT")
            st.write(
                f"Q = {mass if 'Mass' not in calculation else mass_calc:.3f} × {specific_heat} × {temp_change if 'Temperature' not in calculation else delta_T:.3f}")


def orbital_mechanics():
    st.write("**Orbital Mechanics Calculator**")

    calculation = st.selectbox("Calculation Type", [
        "Orbital Velocity",
        "Escape Velocity",
        "Orbital Period (Kepler's 3rd Law)",
        "Gravitational Force"
    ])

    if calculation == "Orbital Velocity":
        st.write("**Orbital Velocity: v = √(GM/r)**")

        col1, col2 = st.columns(2)

        with col1:
            central_body = st.selectbox("Central Body", [
                "Earth", "Moon", "Sun", "Mars", "Jupiter", "Custom"
            ])

            # Masses in kg
            masses = {
                "Earth": 5.972e24,
                "Moon": 7.342e22,
                "Sun": 1.989e30,
                "Mars": 6.39e23,
                "Jupiter": 1.898e27
            }

            if central_body == "Custom":
                M = st.number_input("Mass (kg)", value=5.972e24, format="%.3e")
            else:
                M = masses[central_body]
                st.write(f"Mass of {central_body}: {M:.3e} kg")

        with col2:
            altitude = st.number_input("Altitude above surface (km)", value=400.0, min_value=0.0)

            # Radii in km
            radii = {
                "Earth": 6371,
                "Moon": 1737,
                "Sun": 696000,
                "Mars": 3390,
                "Jupiter": 69911
            }

            if central_body == "Custom":
                radius = st.number_input("Radius of central body (km)", value=6371.0, min_value=1.0)
            else:
                radius = radii[central_body]
                st.write(f"Radius of {central_body}: {radius} km")

        if st.button("Calculate Orbital Velocity"):
            G = 6.67430e-11  # m³/kg·s²
            r = (radius + altitude) * 1000  # Convert to meters

            v = math.sqrt(G * M / r)

            st.success(f"Orbital velocity: {v:.0f} m/s ({v / 1000:.2f} km/s)")

            # Calculate orbital period
            T = 2 * math.pi * math.sqrt(r ** 3 / (G * M))
            T_hours = T / 3600

            st.success(f"Orbital period: {T_hours:.2f} hours ({T_hours / 24:.2f} days)")

            # Show some context
            if central_body == "Earth" and 200 <= altitude <= 600:
                st.info("This is typical for Low Earth Orbit (LEO) satellites")
            elif central_body == "Earth" and altitude > 35000:
                st.info("This altitude is near geostationary orbit")


def cosmic_distances():
    st.write("**Cosmic Distance Calculator**")

    distance_method = st.selectbox("Distance Method", [
        "Parallax Method",
        "Standard Candles (Type Ia Supernovae)",
        "Redshift Distance",
        "Distance Ladder Conversion"
    ])

    if distance_method == "Parallax Method":
        st.write("**Parallax Distance: d (parsecs) = 1 / p (arcseconds)**")

        col1, col2 = st.columns(2)

        with col1:
            calculation = st.selectbox("Calculate", ["Distance (given parallax)", "Parallax (given distance)"])

        with col2:
            if "Distance" in calculation:
                parallax = st.number_input("Parallax (arcseconds)", value=0.1, min_value=1e-6, format="%.6f")
            else:
                distance = st.number_input("Distance (parsecs)", value=10.0, min_value=0.001)

        if st.button("Calculate"):
            if "Distance" in calculation:
                d_parsecs = 1 / parallax
                d_ly = d_parsecs * 3.26  # Convert to light-years

                st.success(f"Distance: {d_parsecs:.2f} parsecs")
                st.success(f"Distance: {d_ly:.2f} light-years")

                # Accuracy note
                if parallax < 0.001:
                    st.warning("Very small parallax - ground-based measurements may be inaccurate")
                elif parallax > 0.1:
                    st.info("Large parallax - this is a very nearby star")

            else:
                p_calc = 1 / distance
                st.success(f"Parallax: {p_calc:.6f} arcseconds")

                if p_calc < 0.001:
                    st.info("This parallax requires space-based telescopes for accurate measurement")

    elif distance_method == "Redshift Distance":
        st.write("**Hubble's Law: v = H₀ × d**")
        st.write("H₀ ≈ 70 km/s/Mpc (Hubble constant)")

        col1, col2 = st.columns(2)

        with col1:
            hubble_constant = st.number_input("Hubble constant (km/s/Mpc)", value=70.0, min_value=50.0, max_value=80.0)
            calculation = st.selectbox("Calculate", ["Distance (given velocity)", "Velocity (given distance)"])

        with col2:
            if "Distance" in calculation:
                velocity = st.number_input("Recession velocity (km/s)", value=7000.0, min_value=0.0)
            else:
                distance = st.number_input("Distance (Mpc)", value=100.0, min_value=0.1)

        if st.button("Calculate"):
            if "Distance" in calculation:
                d_mpc = velocity / hubble_constant
                d_ly = d_mpc * 3.26e6  # Convert Mpc to light-years

                st.success(f"Distance: {d_mpc:.1f} Mpc")
                st.success(f"Distance: {d_ly:.2e} light-years")

                # Redshift calculation (approximate)
                z = velocity / 299792.458  # v/c for small velocities
                st.write(f"**Approximate redshift:** z ≈ {z:.4f}")

            else:
                v_calc = hubble_constant * distance
                st.success(f"Recession velocity: {v_calc:.0f} km/s")

                # Light travel time
                light_travel_time = distance * 3.26e6 / 1e9  # billion years
                st.write(f"**Light travel time:** {light_travel_time:.1f} billion years")


def time_coordinates():
    st.write("**Astronomical Time & Coordinate Systems**")

    tool_type = st.selectbox("Tool Type", [
        "Time Conversions",
        "Coordinate Conversions",
        "Sidereal Time Calculator"
    ])

    if tool_type == "Sidereal Time Calculator":
        st.write("**Sidereal Time Calculator**")
        st.write("Convert between solar time and sidereal time")

        col1, col2 = st.columns(2)

        with col1:
            conversion_type = st.selectbox("Convert", [
                "Solar hours to Sidereal hours",
                "Sidereal hours to Solar hours"
            ])

        with col2:
            if "Solar" in conversion_type.split(" to ")[0]:
                solar_hours = st.number_input("Solar hours", value=24.0, min_value=0.0)
            else:
                sidereal_hours = st.number_input("Sidereal hours", value=24.0, min_value=0.0)

        if st.button("Convert Time"):
            # 1 solar day = 1.002737909 sidereal days
            conversion_factor = 1.002737909

            if "Solar" in conversion_type.split(" to ")[0]:
                sidereal_calc = solar_hours * conversion_factor
                st.success(f"Sidereal time: {sidereal_calc:.6f} hours")

                hours = int(sidereal_calc)
                minutes = int((sidereal_calc - hours) * 60)
                seconds = ((sidereal_calc - hours) * 60 - minutes) * 60

                st.write(f"**Sidereal time:** {hours:02d}h {minutes:02d}m {seconds:04.1f}s")

            else:
                solar_calc = sidereal_hours / conversion_factor
                st.success(f"Solar time: {solar_calc:.6f} hours")

                hours = int(solar_calc)
                minutes = int((solar_calc - hours) * 60)
                seconds = ((solar_calc - hours) * 60 - minutes) * 60

                st.write(f"**Solar time:** {hours:02d}h {minutes:02d}m {seconds:04.1f}s")

            st.write("**Note:** Sidereal day is about 4 minutes shorter than solar day")
