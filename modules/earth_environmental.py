import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
from datetime import datetime, timedelta
import requests
import json


def show_earth_environmental_tools():
    st.header("🌍 Earth & Environmental Science Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Weather Forecasting Tools",
            "Earthquake Data Analysis",
            "Climate Analysis Tools",
            "Geological Age Calculator",
            "Soil Analysis Calculator",
            "Water Quality Analysis",
            "Carbon Footprint Calculator",
            "Air Quality Index Calculator",
            "Renewable Energy Calculator"
        ]
    )

    if tool == "Weather Forecasting Tools":
        weather_forecasting_tools()
    elif tool == "Earthquake Data Analysis":
        earthquake_data_analysis()
    elif tool == "Climate Analysis Tools":
        climate_analysis_tools()
    elif tool == "Geological Age Calculator":
        geological_age_calculator()
    elif tool == "Soil Analysis Calculator":
        soil_analysis_calculator()
    elif tool == "Water Quality Analysis":
        water_quality_analysis()
    elif tool == "Carbon Footprint Calculator":
        carbon_footprint_calculator()
    elif tool == "Air Quality Index Calculator":
        air_quality_calculator()
    elif tool == "Renewable Energy Calculator":
        renewable_energy_calculator()


def weather_forecasting_tools():
    st.subheader("Weather Forecasting Tools")

    tool_type = st.selectbox("Tool Type", [
        "Atmospheric Pressure Analysis",
        "Temperature Trend Analysis",
        "Humidity Calculations",
        "Wind Speed & Direction Analysis",
        "Heat Index Calculator",
        "Wind Chill Calculator",
        "Dew Point Calculator"
    ])

    if tool_type == "Heat Index Calculator":
        st.write("**Heat Index Calculator**")
        st.write("Calculate apparent temperature based on air temperature and relative humidity")

        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input("Air Temperature (°F)", value=85.0, min_value=70.0, max_value=120.0)
            humidity = st.number_input("Relative Humidity (%)", value=60.0, min_value=0.0, max_value=100.0)

        with col2:
            unit = st.selectbox("Temperature Unit", ["Fahrenheit", "Celsius"])

            if unit == "Celsius":
                temp_f = temperature * 9 / 5 + 32
            else:
                temp_f = temperature

        if st.button("Calculate Heat Index"):
            # Heat Index formula (Rothfusz equation)
            if temp_f >= 80 and humidity >= 40:
                hi = -42.379 + 2.04901523 * temp_f + 10.14333127 * humidity - 0.22475541 * temp_f * humidity
                hi += -0.00683783 * temp_f * temp_f - 0.05481717 * humidity * humidity + 0.00122874 * temp_f * temp_f * humidity
                hi += 0.00085282 * temp_f * humidity * humidity - 0.00000199 * temp_f * temp_f * humidity * humidity

                # Adjustments
                if humidity < 13 and 80 <= temp_f <= 112:
                    adjustment = ((13 - humidity) / 4) * math.sqrt((17 - abs(temp_f - 95.)) / 17)
                    hi -= adjustment
                elif humidity > 85 and 80 <= temp_f <= 87:
                    adjustment = ((humidity - 85) / 10) * ((87 - temp_f) / 5)
                    hi += adjustment
            else:
                hi = temp_f

            if unit == "Celsius":
                hi_c = (hi - 32) * 5 / 9
                st.success(f"Heat Index: {hi_c:.1f}°C ({hi:.1f}°F)")
            else:
                st.success(f"Heat Index: {hi:.1f}°F")

            # Heat Index categories
            if hi < 80:
                category = "Caution"
                color = "green"
                description = "Fatigue possible with prolonged exposure and/or physical activity"
            elif hi < 90:
                category = "Extreme Caution"
                color = "yellow"
                description = "Heat exhaustion and heat cramps possible"
            elif hi < 105:
                category = "Danger"
                color = "orange"
                description = "Heat exhaustion and heat cramps likely; heat stroke possible"
            else:
                category = "Extreme Danger"
                color = "red"
                description = "Heat stroke highly likely"

            st.markdown(f"**Risk Level:** <span style='color:{color}'>{category}</span>", unsafe_allow_html=True)
            st.write(f"**Description:** {description}")

    elif tool_type == "Dew Point Calculator":
        st.write("**Dew Point Calculator**")

        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input("Temperature (°C)", value=25.0, min_value=-50.0, max_value=50.0)
            humidity = st.number_input("Relative Humidity (%)", value=60.0, min_value=0.0, max_value=100.0)

        if st.button("Calculate Dew Point"):
            # Magnus formula for dew point
            a = 17.27
            b = 237.7

            alpha = ((a * temperature) / (b + temperature)) + math.log(humidity / 100.0)
            dew_point = (b * alpha) / (a - alpha)

            st.success(f"Dew Point: {dew_point:.1f}°C ({dew_point * 9 / 5 + 32:.1f}°F)")

            # Comfort levels
            if dew_point < 10:
                comfort = "Very dry"
                color = "blue"
            elif dew_point < 16:
                comfort = "Comfortable"
                color = "green"
            elif dew_point < 18:
                comfort = "Getting sticky"
                color = "yellow"
            elif dew_point < 21:
                comfort = "Uncomfortable"
                color = "orange"
            else:
                comfort = "Very humid"
                color = "red"

            st.markdown(f"**Comfort Level:** <span style='color:{color}'>{comfort}</span>", unsafe_allow_html=True)

            # Additional calculations
            vapor_pressure = humidity / 100 * 6.112 * math.exp((17.67 * temperature) / (temperature + 243.5))
            st.write(f"**Vapor Pressure:** {vapor_pressure:.2f} hPa")


def earthquake_data_analysis():
    st.subheader("Earthquake Data Analysis")

    analysis_type = st.selectbox("Analysis Type", [
        "Richter Scale Calculator",
        "Seismic Energy Calculator",
        "Distance from Epicenter",
        "Earthquake Intensity Analysis",
        "P-Wave & S-Wave Analysis"
    ])

    if analysis_type == "Richter Scale Calculator":
        st.write("**Richter Scale Magnitude Calculator**")
        st.write("Calculate earthquake magnitude from seismic wave amplitude")

        col1, col2 = st.columns(2)

        with col1:
            amplitude = st.number_input("Maximum Amplitude (mm)", value=10.0, min_value=0.1, format="%.3f")
            distance = st.number_input("Distance from Epicenter (km)", value=100.0, min_value=1.0)

        with col2:
            calculation_type = st.selectbox("Calculate", [
                "Magnitude (given amplitude)",
                "Energy Released",
                "Compare Magnitudes"
            ])

        if calculation_type == "Magnitude (given amplitude)":
            if st.button("Calculate Magnitude"):
                # Richter scale formula: M = log10(A) + 3*log10(8*t) - 2.92
                # Simplified: M = log10(A) + f(distance)
                magnitude = math.log10(amplitude) + 3 * math.log10(distance / 100)

                st.success(f"**Richter Magnitude:** {magnitude:.2f}")

                # Earthquake classification
                if magnitude < 2.0:
                    classification = "Micro"
                    effects = "Not felt by people"
                elif magnitude < 3.0:
                    classification = "Minor"
                    effects = "Felt by few people"
                elif magnitude < 4.0:
                    classification = "Light"
                    effects = "Felt by many people"
                elif magnitude < 5.0:
                    classification = "Moderate"
                    effects = "Some damage to weak structures"
                elif magnitude < 6.0:
                    classification = "Strong"
                    effects = "Moderate damage"
                elif magnitude < 7.0:
                    classification = "Major"
                    effects = "Serious damage"
                elif magnitude < 8.0:
                    classification = "Great"
                    effects = "Severe damage"
                else:
                    classification = "Extreme"
                    effects = "Devastating damage"

                st.write(f"**Classification:** {classification}")
                st.write(f"**Typical Effects:** {effects}")

        elif calculation_type == "Energy Released":
            magnitude = st.number_input("Earthquake Magnitude", value=6.0, min_value=1.0, max_value=10.0)

            if st.button("Calculate Energy"):
                # Energy formula: log10(E) = 1.5*M + 4.8
                log_energy = 1.5 * magnitude + 4.8
                energy_joules = 10 ** log_energy
                energy_tnt = energy_joules / 4.184e9  # Convert to TNT equivalent

                st.success(f"**Energy Released:** {energy_joules:.2e} Joules")
                st.success(f"**TNT Equivalent:** {energy_tnt:.2e} kg")

                # Compare to nuclear weapons
                if energy_tnt > 1e9:
                    nuclear_comparison = energy_tnt / 1e9
                    st.write(f"**Equivalent to:** {nuclear_comparison:.1f} megatons of TNT")
                elif energy_tnt > 1e6:
                    nuclear_comparison = energy_tnt / 1e6
                    st.write(f"**Equivalent to:** {nuclear_comparison:.1f} kilotons of TNT")

    elif analysis_type == "P-Wave & S-Wave Analysis":
        st.write("**P-Wave & S-Wave Analysis**")
        st.write("Analyze seismic wave arrival times to determine distance to epicenter")

        col1, col2 = st.columns(2)

        with col1:
            p_wave_time = st.time_input("P-wave arrival time", value=datetime.now().time())
            s_wave_time = st.time_input("S-wave arrival time", value=(datetime.now() + timedelta(seconds=30)).time())

        with col2:
            # Convert time to seconds for calculation
            p_seconds = p_wave_time.hour * 3600 + p_wave_time.minute * 60 + p_wave_time.second
            s_seconds = s_wave_time.hour * 3600 + s_wave_time.minute * 60 + s_wave_time.second

            time_difference = s_seconds - p_seconds
            st.write(f"**Time Difference:** {time_difference} seconds")

        if st.button("Calculate Distance to Epicenter"):
            if time_difference > 0:
                # Average velocities: P-wave ~6 km/s, S-wave ~3.5 km/s
                p_velocity = 6.0  # km/s
                s_velocity = 3.5  # km/s

                # Distance = (time_diff * Vp * Vs) / (Vp - Vs)
                distance = (time_difference * p_velocity * s_velocity) / (p_velocity - s_velocity)

                st.success(f"**Distance to Epicenter:** {distance:.1f} km")

                # Travel times
                p_travel_time = distance / p_velocity
                s_travel_time = distance / s_velocity

                st.write(f"**P-wave travel time:** {p_travel_time:.1f} seconds")
                st.write(f"**S-wave travel time:** {s_travel_time:.1f} seconds")

                # Create travel time graph
                distances = np.linspace(0, distance * 2, 100)
                p_times = distances / p_velocity
                s_times = distances / s_velocity

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=distances, y=p_times, mode='lines', name='P-wave'))
                fig.add_trace(go.Scatter(x=distances, y=s_times, mode='lines', name='S-wave'))
                fig.add_trace(go.Scatter(x=[distance], y=[p_travel_time], mode='markers',
                                         marker=dict(size=10, color='red'), name='Your location'))

                fig.update_layout(
                    title="Seismic Wave Travel Times",
                    xaxis_title="Distance (km)",
                    yaxis_title="Travel Time (s)"
                )

                st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("S-wave time must be after P-wave time")


def climate_analysis_tools():
    st.subheader("Climate Analysis Tools")

    tool_type = st.selectbox("Tool Type", [
        "Temperature Anomaly Calculator",
        "Precipitation Analysis",
        "Growing Degree Days",
        "Evapotranspiration Calculator",
        "Climate Change Indicators",
        "Seasonal Analysis"
    ])

    if tool_type == "Growing Degree Days":
        st.write("**Growing Degree Days Calculator**")
        st.write("Calculate accumulated heat units for crop development")

        col1, col2 = st.columns(2)

        with col1:
            base_temp = st.number_input("Base Temperature (°C)", value=10.0, help="Minimum temperature for growth")
            max_temp_limit = st.number_input("Maximum Temperature (°C)", value=30.0,
                                             help="Maximum effective temperature")

        with col2:
            input_method = st.selectbox("Input Method", ["Daily Temperatures", "Temperature Range"])

        if input_method == "Daily Temperatures":
            daily_temps = st.text_area(
                "Daily Average Temperatures (°C, comma-separated)",
                value="15, 18, 22, 25, 28, 24, 20, 17, 19, 23"
            )

            if st.button("Calculate GDD"):
                try:
                    temps = [float(x.strip()) for x in daily_temps.split(",")]

                    gdd_values = []
                    cumulative_gdd = 0

                    for temp in temps:
                        # GDD = (Daily Average Temp - Base Temp), but not less than 0
                        effective_temp = min(temp, max_temp_limit)
                        daily_gdd = max(0, effective_temp - base_temp)
                        gdd_values.append(daily_gdd)
                        cumulative_gdd += daily_gdd

                    st.success(f"**Total Growing Degree Days:** {cumulative_gdd:.1f}")
                    st.write(f"**Average Daily GDD:** {cumulative_gdd / len(temps):.1f}")

                    # Create GDD accumulation chart
                    days = list(range(1, len(temps) + 1))
                    cumulative_values = np.cumsum(gdd_values)

                    fig = make_subplots(rows=2, cols=1,
                                        subplot_titles=("Daily GDD", "Cumulative GDD"))

                    fig.add_trace(go.Bar(x=days, y=gdd_values, name="Daily GDD"), row=1, col=1)
                    fig.add_trace(go.Scatter(x=days, y=cumulative_values, mode='lines+markers',
                                             name="Cumulative GDD"), row=2, col=1)

                    fig.update_layout(height=600, title="Growing Degree Days Analysis")
                    st.plotly_chart(fig, use_container_width=True)

                    # Crop development stages (example for corn)
                    corn_stages = {
                        "Emergence": 125,
                        "6-leaf": 340,
                        "12-leaf": 665,
                        "Tasseling": 1100,
                        "Silking": 1400,
                        "Physiological Maturity": 2700
                    }

                    st.write("**Corn Development Stages (example):**")
                    for stage, required_gdd in corn_stages.items():
                        if cumulative_gdd >= required_gdd:
                            st.write(f"✅ {stage}: {required_gdd} GDD (Achieved)")
                        else:
                            remaining = required_gdd - cumulative_gdd
                            st.write(f"⏳ {stage}: {required_gdd} GDD ({remaining:.0f} GDD remaining)")

                except ValueError:
                    st.error("Please enter valid temperature values separated by commas")

    elif tool_type == "Evapotranspiration Calculator":
        st.write("**Evapotranspiration Calculator (Penman-Monteith Method)**")

        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input("Average Temperature (°C)", value=25.0)
            humidity = st.number_input("Relative Humidity (%)", value=60.0, min_value=0.0, max_value=100.0)
            wind_speed = st.number_input("Wind Speed (m/s)", value=2.0, min_value=0.0)

        with col2:
            solar_radiation = st.number_input("Solar Radiation (MJ/m²/day)", value=25.0, min_value=0.0)
            crop_coefficient = st.number_input("Crop Coefficient (Kc)", value=1.0, min_value=0.1, max_value=2.0)

        if st.button("Calculate Evapotranspiration"):
            # Simplified Penman-Monteith calculation
            # Constants
            albedo = 0.23  # Grass reference
            stefan_boltzmann = 4.903e-9  # MJ/K⁴/m²/day

            # Saturation vapor pressure
            es = 0.6108 * math.exp((17.27 * temperature) / (temperature + 237.3))

            # Actual vapor pressure
            ea = es * humidity / 100

            # Slope of vapor pressure curve
            delta = 4098 * es / ((temperature + 237.3) ** 2)

            # Psychrometric constant (approximate)
            gamma = 0.665  # kPa/°C

            # Net radiation (simplified)
            rn = solar_radiation * (1 - albedo) - stefan_boltzmann * ((temperature + 273.16) ** 4)

            # Reference evapotranspiration (ET0)
            et0_numerator = 0.408 * delta * rn + gamma * 900 / (temperature + 273) * wind_speed * (es - ea)
            et0_denominator = delta + gamma * (1 + 0.34 * wind_speed)
            et0 = et0_numerator / et0_denominator

            # Crop evapotranspiration
            etc = crop_coefficient * et0

            st.success(f"**Reference Evapotranspiration (ET₀):** {et0:.2f} mm/day")
            st.success(f"**Crop Evapotranspiration (ETc):** {etc:.2f} mm/day")

            # Convert to other units
            st.write(f"**Monthly ETc (30 days):** {etc * 30:.1f} mm")
            st.write(f"**Annual ETc (365 days):** {etc * 365:.0f} mm")

            # Water requirement
            irrigation_efficiency = st.slider("Irrigation Efficiency (%)", 50, 95, 80)
            water_requirement = etc / (irrigation_efficiency / 100)

            st.write(f"**Water Requirement:** {water_requirement:.2f} mm/day")
            st.write(f"**(considering {irrigation_efficiency}% efficiency)**")


def geological_age_calculator():
    st.subheader("Geological Age Calculator")

    calculator_type = st.selectbox("Calculator Type", [
        "Radioactive Decay Dating",
        "Stratigraphic Age Estimation",
        "Half-life Calculator",
        "Geological Time Scale"
    ])

    if calculator_type == "Radioactive Decay Dating":
        st.write("**Radioactive Decay Dating Calculator**")

        isotope = st.selectbox("Isotope", [
            "Carbon-14 (5,730 years)",
            "Potassium-40 (1.25 billion years)",
            "Uranium-238 (4.47 billion years)",
            "Rubidium-87 (48.8 billion years)",
            "Custom"
        ])

        col1, col2 = st.columns(2)

        with col1:
            if isotope == "Custom":
                half_life = st.number_input("Half-life (years)", value=5730.0, min_value=1.0, format="%.1f")
                isotope_name = st.text_input("Isotope name", value="Custom isotope")
            else:
                half_lives = {
                    "Carbon-14 (5,730 years)": 5730,
                    "Potassium-40 (1.25 billion years)": 1.25e9,
                    "Uranium-238 (4.47 billion years)": 4.47e9,
                    "Rubidium-87 (48.8 billion years)": 48.8e9
                }
                half_life = half_lives[isotope]
                isotope_name = isotope.split(" ")[0]

            calculation_type = st.selectbox("Calculate", [
                "Age (given remaining ratio)",
                "Remaining ratio (given age)"
            ])

        with col2:
            if "given remaining ratio" in calculation_type:
                remaining_ratio = st.number_input("Remaining ratio (fraction)", value=0.5, min_value=0.001,
                                                  max_value=1.0)
            else:
                age = st.number_input("Age (years)", value=5730.0, min_value=0.0)

        if st.button("Calculate"):
            decay_constant = math.log(2) / half_life

            if "Age" in calculation_type:
                # Age = -ln(N/N0) / λ
                calculated_age = -math.log(remaining_ratio) / decay_constant

                st.success(f"**Calculated Age:** {calculated_age:.0f} years")

                # Convert to more readable units
                if calculated_age > 1e9:
                    st.write(f"**Age:** {calculated_age / 1e9:.2f} billion years")
                elif calculated_age > 1e6:
                    st.write(f"**Age:** {calculated_age / 1e6:.1f} million years")
                elif calculated_age > 1e3:
                    st.write(f"**Age:** {calculated_age / 1e3:.1f} thousand years")

                # Geological context
                if isotope_name == "Carbon-14":
                    if calculated_age > 50000:
                        st.warning("Age exceeds reliable range for Carbon-14 dating")
                    else:
                        st.info("Suitable for dating organic materials")

            else:
                # N/N0 = e^(-λt)
                calculated_ratio = math.exp(-decay_constant * age)

                st.success(f"**Remaining Ratio:** {calculated_ratio:.6f}")
                st.write(f"**Percentage Remaining:** {calculated_ratio * 100:.4f}%")
                st.write(f"**Percentage Decayed:** {(1 - calculated_ratio) * 100:.4f}%")

            # Decay curve visualization
            if isotope_name == "Carbon-14":
                time_range = np.linspace(0, 50000, 1000)
            else:
                time_range = np.linspace(0, half_life * 5, 1000)

            ratio_curve = np.exp(-decay_constant * time_range)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=time_range, y=ratio_curve, mode='lines',
                                     name=f'{isotope_name} Decay'))

            # Mark half-life points
            for i in range(1, 6):
                half_life_time = half_life * i
                half_life_ratio = 0.5 ** i
                if half_life_time <= time_range[-1]:
                    fig.add_trace(go.Scatter(x=[half_life_time], y=[half_life_ratio],
                                             mode='markers', marker=dict(size=8, color='red'),
                                             name=f'{i} half-life(s)'))

            fig.update_layout(
                title=f"{isotope_name} Radioactive Decay",
                xaxis_title="Time (years)",
                yaxis_title="Remaining Fraction",
                yaxis=dict(range=[0, 1])
            )

            st.plotly_chart(fig, use_container_width=True)

    elif calculator_type == "Geological Time Scale":
        st.write("**Geological Time Scale Reference**")

        # Geological time periods
        time_scale = {
            "Phanerozoic Eon": {
                "start": 541,
                "periods": {
                    "Quaternary": {"start": 2.6, "epochs": ["Holocene (0.01)", "Pleistocene (2.6)"]},
                    "Neogene": {"start": 23, "epochs": ["Pliocene (5.3)", "Miocene (23)"]},
                    "Paleogene": {"start": 66, "epochs": ["Oligocene (34)", "Eocene (56)", "Paleocene (66)"]},
                    "Cretaceous": {"start": 145, "epochs": []},
                    "Jurassic": {"start": 201, "epochs": []},
                    "Triassic": {"start": 252, "epochs": []},
                    "Permian": {"start": 299, "epochs": []},
                    "Carboniferous": {"start": 359, "epochs": []},
                    "Devonian": {"start": 419, "epochs": []},
                    "Silurian": {"start": 444, "epochs": []},
                    "Ordovician": {"start": 485, "epochs": []},
                    "Cambrian": {"start": 541, "epochs": []}
                }
            }
        }

        age_input = st.number_input("Enter age (million years ago)", value=65.0, min_value=0.0, max_value=4600.0)

        if st.button("Find Geological Period"):
            found_period = None

            for period, data in time_scale["Phanerozoic Eon"]["periods"].items():
                if age_input >= data["start"]:
                    found_period = period
                    break

            if found_period:
                st.success(f"**Geological Period:** {found_period}")
                st.write(
                    f"**Age Range:** {time_scale['Phanerozoic Eon']['periods'][found_period]['start']} - {age_input} million years ago")

                # Show major events
                events = {
                    "Quaternary": "Ice ages, human evolution",
                    "Neogene": "Grasslands expand, mammals diversify",
                    "Paleogene": "Mammals and birds diversify",
                    "Cretaceous": "Flowering plants, dinosaur extinction (66 Ma)",
                    "Jurassic": "Dinosaurs dominant, first birds",
                    "Triassic": "First dinosaurs and mammals",
                    "Permian": "Largest mass extinction (252 Ma)",
                    "Carboniferous": "Coal forests, first reptiles",
                    "Devonian": "Age of fishes, first forests",
                    "Silurian": "First land plants",
                    "Ordovician": "Marine life diversifies",
                    "Cambrian": "Cambrian explosion of life"
                }

                if found_period in events:
                    st.write(f"**Major Events:** {events[found_period]}")
            else:
                if age_input > 541:
                    st.write("**Era:** Precambrian")
                    if age_input > 4000:
                        st.write("**Eon:** Hadean (4600-4000 Ma)")
                    elif age_input > 2500:
                        st.write("**Eon:** Archean (4000-2500 Ma)")
                    else:
                        st.write("**Eon:** Proterozoic (2500-541 Ma)")


def soil_analysis_calculator():
    st.subheader("Soil Analysis Calculator")

    analysis_type = st.selectbox("Analysis Type", [
        "Soil pH Analysis",
        "Nutrient Content Calculator",
        "Soil Texture Classification",
        "Soil Organic Matter",
        "Fertilizer Recommendation"
    ])

    if analysis_type == "Soil pH Analysis":
        st.write("**Soil pH Analysis and Recommendations**")

        col1, col2 = st.columns(2)

        with col1:
            ph_value = st.number_input("Soil pH", value=6.5, min_value=3.0, max_value=10.0)
            crop_type = st.selectbox("Crop Type", [
                "Vegetables (general)",
                "Corn",
                "Wheat",
                "Soybeans",
                "Potatoes",
                "Blueberries",
                "Grass/Lawn"
            ])

        with col2:
            # Optimal pH ranges for different crops
            optimal_ph = {
                "Vegetables (general)": (6.0, 7.0),
                "Corn": (6.0, 6.8),
                "Wheat": (6.0, 7.0),
                "Soybeans": (6.0, 7.0),
                "Potatoes": (5.2, 6.2),
                "Blueberries": (4.5, 5.5),
                "Grass/Lawn": (6.0, 7.0)
            }

            opt_min, opt_max = optimal_ph[crop_type]
            st.write(f"**Optimal pH for {crop_type}:** {opt_min} - {opt_max}")

        if st.button("Analyze pH"):
            # pH classification
            if ph_value < 4.5:
                classification = "Extremely Acidic"
                color = "red"
            elif ph_value < 5.5:
                classification = "Very Acidic"
                color = "orange"
            elif ph_value < 6.0:
                classification = "Moderately Acidic"
                color = "yellow"
            elif ph_value < 7.0:
                classification = "Slightly Acidic"
                color = "lightgreen"
            elif ph_value == 7.0:
                classification = "Neutral"
                color = "green"
            elif ph_value < 7.5:
                classification = "Slightly Alkaline"
                color = "lightblue"
            elif ph_value < 8.5:
                classification = "Moderately Alkaline"
                color = "blue"
            else:
                classification = "Very Alkaline"
                color = "darkblue"

            st.markdown(f"**Soil Classification:** <span style='color:{color}'>{classification}</span>",
                        unsafe_allow_html=True)

            # Nutrient availability analysis
            st.write("**Nutrient Availability:**")

            nutrients = {
                "Nitrogen": "optimal" if 6.0 <= ph_value <= 8.0 else "reduced",
                "Phosphorus": "optimal" if 6.0 <= ph_value <= 7.0 else "reduced",
                "Potassium": "optimal" if 6.0 <= ph_value <= 8.0 else "reduced",
                "Iron": "optimal" if ph_value <= 6.5 else "deficient",
                "Manganese": "optimal" if ph_value <= 6.5 else "reduced",
                "Zinc": "optimal" if ph_value <= 7.0 else "reduced"
            }

            for nutrient, availability in nutrients.items():
                if availability == "optimal":
                    st.write(f"✅ {nutrient}: Good availability")
                elif availability == "reduced":
                    st.write(f"⚠️ {nutrient}: Reduced availability")
                else:
                    st.write(f"❌ {nutrient}: Poor availability")

            # Recommendations
            st.write("**Recommendations:**")

            if ph_value < opt_min:
                ph_increase = opt_min - ph_value
                lime_needed = ph_increase * 2000  # Rough estimate: 2000 lbs/acre per pH unit
                st.write(f"🔧 **Raise pH by {ph_increase:.1f} units**")
                st.write(f"💡 **Add lime:** ~{lime_needed:.0f} lbs/acre")
                st.write("📋 **Methods:** Agricultural lime, wood ash, bone meal")

            elif ph_value > opt_max:
                ph_decrease = ph_value - opt_max
                st.write(f"🔧 **Lower pH by {ph_decrease:.1f} units**")
                st.write("💡 **Add sulfur or organic matter**")
                st.write("📋 **Methods:** Elemental sulfur, compost, peat moss")
            else:
                st.write("✅ **pH is optimal for selected crop**")

    elif analysis_type == "Soil Texture Classification":
        st.write("**Soil Texture Classification (USDA System)**")

        col1, col2 = st.columns(2)

        with col1:
            sand_percent = st.number_input("Sand (%)", value=40.0, min_value=0.0, max_value=100.0)
            clay_percent = st.number_input("Clay (%)", value=20.0, min_value=0.0, max_value=100.0)

        with col2:
            silt_percent = 100 - sand_percent - clay_percent
            st.write(f"**Calculated Silt (%):** {silt_percent:.1f}")

            if silt_percent < 0:
                st.error("Total percentages cannot exceed 100%")
                return

        if st.button("Classify Soil Texture"):
            # USDA soil texture classification
            def classify_soil_texture(sand, silt, clay):
                if clay >= 40:
                    if sand >= 45:
                        return "Sandy Clay"
                    elif sand >= 20:
                        return "Clay"
                    else:
                        return "Silty Clay"
                elif clay >= 27:
                    if sand >= 20 and sand < 45:
                        return "Clay Loam"
                    elif sand >= 45:
                        return "Sandy Clay Loam"
                    else:
                        return "Silty Clay Loam"
                elif clay >= 7 and clay < 27:
                    if sand >= 52:
                        return "Sandy Loam"
                    elif sand >= 23 and sand < 52:
                        return "Loam"
                    elif sand < 50 and silt >= 28:
                        return "Silt Loam"
                    else:
                        return "Silt"
                else:  # clay < 7
                    if sand >= 85:
                        return "Sand"
                    elif sand >= 70:
                        return "Loamy Sand"
                    else:
                        return "Silt"

            texture_class = classify_soil_texture(sand_percent, silt_percent, clay_percent)
            st.success(f"**Soil Texture Class:** {texture_class}")

            # Soil properties based on texture
            properties = {
                "Sand": {"drainage": "Excellent", "water_holding": "Poor", "nutrients": "Low"},
                "Loamy Sand": {"drainage": "Good", "water_holding": "Fair", "nutrients": "Low"},
                "Sandy Loam": {"drainage": "Good", "water_holding": "Good", "nutrients": "Moderate"},
                "Loam": {"drainage": "Moderate", "water_holding": "Good", "nutrients": "Good"},
                "Silt Loam": {"drainage": "Moderate", "water_holding": "Excellent", "nutrients": "Good"},
                "Silt": {"drainage": "Poor", "water_holding": "Excellent", "nutrients": "Moderate"},
                "Sandy Clay Loam": {"drainage": "Moderate", "water_holding": "Good", "nutrients": "Good"},
                "Clay Loam": {"drainage": "Poor", "water_holding": "Excellent", "nutrients": "Excellent"},
                "Silty Clay Loam": {"drainage": "Poor", "water_holding": "Excellent", "nutrients": "Excellent"},
                "Sandy Clay": {"drainage": "Poor", "water_holding": "Good", "nutrients": "Good"},
                "Silty Clay": {"drainage": "Very Poor", "water_holding": "Excellent", "nutrients": "Excellent"},
                "Clay": {"drainage": "Very Poor", "water_holding": "Excellent", "nutrients": "Excellent"}
            }

            if texture_class in properties:
                props = properties[texture_class]
                st.write("**Soil Properties:**")
                st.write(f"🚰 **Drainage:** {props['drainage']}")
                st.write(f"💧 **Water Holding Capacity:** {props['water_holding']}")
                st.write(f"🌱 **Nutrient Retention:** {props['nutrients']}")

            # Soil triangle visualization
            fig = go.Figure()

            # Add soil texture point
            fig.add_trace(go.Scatter(
                x=[sand_percent],
                y=[clay_percent],
                mode='markers',
                marker=dict(size=15, color='red'),
                name=f'Your Soil ({texture_class})'
            ))

            fig.update_layout(
                title="Soil Texture Triangle",
                xaxis_title="Sand (%)",
                yaxis_title="Clay (%)",
                xaxis=dict(range=[0, 100]),
                yaxis=dict(range=[0, 100])
            )

            st.plotly_chart(fig, use_container_width=True)


def water_quality_analysis():
    st.subheader("Water Quality Analysis")

    analysis_type = st.selectbox("Analysis Type", [
        "Drinking Water Standards",
        "pH and Alkalinity",
        "Dissolved Oxygen Calculator",
        "Water Hardness Calculator",
        "Turbidity Analysis"
    ])

    if analysis_type == "Drinking Water Standards":
        st.write("**Drinking Water Quality Assessment**")

        # WHO/EPA standards for common parameters
        standards = {
            "pH": {"min": 6.5, "max": 8.5, "unit": "", "parameter": "pH"},
            "Turbidity": {"min": 0, "max": 4, "unit": "NTU", "parameter": "Turbidity"},
            "Chlorine": {"min": 0.2, "max": 4, "unit": "mg/L", "parameter": "Free Chlorine"},
            "Fluoride": {"min": 0.5, "max": 1.5, "unit": "mg/L", "parameter": "Fluoride"},
            "Iron": {"min": 0, "max": 0.3, "unit": "mg/L", "parameter": "Iron"},
            "Manganese": {"min": 0, "max": 0.05, "unit": "mg/L", "parameter": "Manganese"},
            "Nitrate": {"min": 0, "max": 45, "unit": "mg/L", "parameter": "Nitrate (as NO₃⁻)"},
            "Lead": {"min": 0, "max": 0.01, "unit": "mg/L", "parameter": "Lead"}
        }

        st.write("**Enter Water Quality Parameters:**")

        results = {}
        for param, standard in standards.items():
            col1, col2 = st.columns([2, 1])
            with col1:
                value = st.number_input(
                    f"{standard['parameter']} ({standard['unit']})",
                    value=standard['max'] / 2,
                    min_value=0.0,
                    key=param
                )
                results[param] = value

            with col2:
                if standard['min'] <= value <= standard['max']:
                    st.success("✅ Safe")
                else:
                    st.error("❌ Unsafe")

        if st.button("Generate Water Quality Report"):
            st.write("**Water Quality Assessment Report**")

            safe_count = 0
            total_count = len(standards)

            for param, standard in standards.items():
                value = results[param]

                st.write(f"**{standard['parameter']}:**")
                st.write(f"Measured: {value} {standard['unit']}")
                st.write(f"Standard: {standard['min']} - {standard['max']} {standard['unit']}")

                if standard['min'] <= value <= standard['max']:
                    st.write("✅ **Status:** Within acceptable limits")
                    safe_count += 1
                else:
                    if value < standard['min']:
                        st.write("⚠️ **Status:** Below minimum recommended level")
                    else:
                        st.write("❌ **Status:** Exceeds maximum allowable limit")

                st.write("---")

            # Overall assessment
            compliance_rate = (safe_count / total_count) * 100

            st.write("**Overall Assessment:**")
            st.write(f"Parameters in compliance: {safe_count}/{total_count} ({compliance_rate:.1f}%)")

            if compliance_rate == 100:
                st.success("🎉 **EXCELLENT:** All parameters meet drinking water standards")
            elif compliance_rate >= 80:
                st.warning("⚠️ **GOOD:** Most parameters meet standards, minor issues detected")
            elif compliance_rate >= 60:
                st.warning("⚠️ **FAIR:** Several parameters need attention")
            else:
                st.error("🚨 **POOR:** Multiple parameters exceed safe limits")

    elif analysis_type == "Dissolved Oxygen Calculator":
        st.write("**Dissolved Oxygen Analysis**")

        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input("Water Temperature (°C)", value=20.0, min_value=0.0, max_value=40.0)
            pressure = st.number_input("Atmospheric Pressure (kPa)", value=101.325, min_value=80.0, max_value=110.0)

        with col2:
            salinity = st.number_input("Salinity (ppt)", value=0.0, min_value=0.0, max_value=40.0)
            measured_do = st.number_input("Measured DO (mg/L)", value=8.0, min_value=0.0)

        if st.button("Analyze Dissolved Oxygen"):
            # Calculate saturation DO using modified Weiss equation
            # Simplified calculation for freshwater

            # Temperature in Kelvin
            T_k = temperature + 273.15

            # Saturation DO for freshwater (mg/L)
            ln_do_sat = -139.34411 + (1.575701e5 / T_k) - (6.642308e7 / T_k ** 2) + (1.243800e10 / T_k ** 3) - (
                        8.621949e11 / T_k ** 4)
            do_sat_fresh = math.exp(ln_do_sat)

            # Correct for salinity (simplified)
            do_sat = do_sat_fresh * (1 - 0.000975 * salinity)

            # Correct for pressure
            do_sat = do_sat * (pressure / 101.325)

            # Calculate percent saturation
            percent_saturation = (measured_do / do_sat) * 100

            st.success(f"**Saturation DO:** {do_sat:.2f} mg/L")
            st.success(f"**Percent Saturation:** {percent_saturation:.1f}%")

            # Water quality assessment
            if percent_saturation >= 90:
                quality = "Excellent"
                color = "green"
                description = "High oxygen levels, excellent for aquatic life"
            elif percent_saturation >= 70:
                quality = "Good"
                color = "lightgreen"
                description = "Adequate oxygen levels for most aquatic life"
            elif percent_saturation >= 50:
                quality = "Fair"
                color = "yellow"
                description = "Moderate oxygen levels, some stress on aquatic life"
            elif percent_saturation >= 30:
                quality = "Poor"
                color = "orange"
                description = "Low oxygen levels, significant stress on aquatic life"
            else:
                quality = "Very Poor"
                color = "red"
                description = "Critically low oxygen levels, fish kills likely"

            st.markdown(f"**Water Quality:** <span style='color:{color}'>{quality}</span>", unsafe_allow_html=True)
            st.write(f"**Assessment:** {description}")

            # Additional information
            st.write("**Guidelines:**")
            st.write("• > 80% saturation: Excellent for fish")
            st.write("• 60-80% saturation: Good for most aquatic life")
            st.write("• 40-60% saturation: Stressful for sensitive species")
            st.write("• < 40% saturation: Critical for aquatic life")


def carbon_footprint_calculator():
    st.subheader("Carbon Footprint Calculator")

    calculator_type = st.selectbox("Calculator Type", [
        "Personal Carbon Footprint",
        "Vehicle Emissions",
        "Energy Consumption",
        "Waste Impact"
    ])

    if calculator_type == "Personal Carbon Footprint":
        st.write("**Personal Annual Carbon Footprint Calculator**")

        # Transportation
        st.write("**🚗 Transportation**")
        col1, col2 = st.columns(2)

        with col1:
            car_miles = st.number_input("Car miles per year", value=12000, min_value=0)
            car_mpg = st.number_input("Car fuel efficiency (MPG)", value=25.0, min_value=1.0)

        with col2:
            flight_hours = st.number_input("Flight hours per year", value=10.0, min_value=0.0)
            public_transport = st.number_input("Public transport miles per year", value=2000, min_value=0)

        # Energy
        st.write("**⚡ Energy Consumption**")
        col1, col2 = st.columns(2)

        with col1:
            electricity_kwh = st.number_input("Electricity usage (kWh/year)", value=10000, min_value=0)
            natural_gas_therms = st.number_input("Natural gas usage (therms/year)", value=800, min_value=0)

        with col2:
            energy_source = st.selectbox("Primary electricity source", [
                "National Average", "Coal", "Natural Gas", "Nuclear", "Renewable"
            ])

        # Lifestyle
        st.write("**🍽️ Diet & Lifestyle**")
        col1, col2 = st.columns(2)

        with col1:
            diet_type = st.selectbox("Diet type", [
                "Average", "High meat", "Low meat", "Vegetarian", "Vegan"
            ])

        with col2:
            waste_level = st.selectbox("Waste/recycling habits", [
                "Average", "Low waste/high recycling", "High waste/low recycling"
            ])

        if st.button("Calculate Carbon Footprint"):
            total_co2 = 0
            breakdown = {}

            # Transportation emissions
            car_co2 = (car_miles / car_mpg) * 19.6  # lbs CO2 per gallon of gasoline
            breakdown["Car"] = car_co2

            flight_co2 = flight_hours * 90  # Approximate lbs CO2 per flight hour
            breakdown["Flights"] = flight_co2

            public_co2 = public_transport * 0.33  # lbs CO2 per mile for public transport
            breakdown["Public Transport"] = public_co2

            # Energy emissions
            electricity_factors = {
                "National Average": 0.92,
                "Coal": 2.23,
                "Natural Gas": 0.91,
                "Nuclear": 0.01,
                "Renewable": 0.01
            }

            electricity_co2 = electricity_kwh * electricity_factors[energy_source]
            breakdown["Electricity"] = electricity_co2

            gas_co2 = natural_gas_therms * 11.7  # lbs CO2 per therm
            breakdown["Natural Gas"] = gas_co2

            # Diet emissions
            diet_factors = {
                "Average": 1.0,
                "High meat": 1.4,
                "Low meat": 0.8,
                "Vegetarian": 0.6,
                "Vegan": 0.4
            }

            diet_co2 = 4000 * diet_factors[diet_type]  # Base 4000 lbs CO2/year
            breakdown["Diet"] = diet_co2

            # Waste emissions
            waste_factors = {
                "Average": 1.0,
                "Low waste/high recycling": 0.7,
                "High waste/low recycling": 1.3
            }

            waste_co2 = 1000 * waste_factors[waste_level]  # Base 1000 lbs CO2/year
            breakdown["Waste"] = waste_co2

            total_co2 = sum(breakdown.values())
            total_tons = total_co2 / 2000  # Convert to tons

            st.write("**Carbon Footprint Results:**")
            st.success(f"**Total Annual CO₂ Emissions:** {total_tons:.1f} tons ({total_co2:.0f} lbs)")

            # Compare to average
            us_average = 16.0  # tons CO2 per person per year
            global_average = 4.8  # tons CO2 per person per year

            st.write(f"**Comparison:**")
            st.write(f"• US Average: {us_average} tons/year")
            st.write(f"• Global Average: {global_average} tons/year")
            st.write(f"• Your footprint is {total_tons / us_average:.1f}x the US average")

            # Breakdown visualization
            categories = list(breakdown.keys())
            values = list(breakdown.values())

            fig = go.Figure(data=[go.Pie(labels=categories, values=values)])
            fig.update_layout(title="Carbon Footprint Breakdown")
            st.plotly_chart(fig, use_container_width=True)

            # Recommendations
            st.write("**Reduction Recommendations:**")

            largest_category = max(breakdown, key=breakdown.get)

            recommendations = {
                "Car": "Consider carpooling, public transport, or electric vehicle",
                "Flights": "Reduce air travel or purchase carbon offsets",
                "Electricity": "Switch to renewable energy, improve home efficiency",
                "Natural Gas": "Improve insulation, consider heat pump",
                "Diet": "Reduce meat consumption, buy local produce",
                "Waste": "Increase recycling, reduce consumption"
            }

            st.write(f"🎯 **Priority:** {largest_category} ({breakdown[largest_category]:.0f} lbs CO₂)")
            st.write(f"💡 **Suggestion:** {recommendations[largest_category]}")


def air_quality_calculator():
    st.subheader("Air Quality Index (AQI) Calculator")

    calculator_type = st.selectbox("Calculator Type", [
        "AQI Calculator",
        "Pollutant Concentrations",
        "Health Impact Assessment"
    ])

    if calculator_type == "AQI Calculator":
        st.write("**Air Quality Index Calculator**")
        st.write("Calculate AQI from pollutant concentrations")

        pollutant = st.selectbox("Primary Pollutant", [
            "PM2.5 (μg/m³)",
            "PM10 (μg/m³)",
            "Ozone (ppb)",
            "NO2 (ppb)",
            "SO2 (ppb)",
            "CO (ppm)"
        ])

        concentration = st.number_input("Concentration", value=25.0, min_value=0.0)

        if st.button("Calculate AQI"):
            # AQI breakpoints (simplified EPA standards)
            breakpoints = {
                "PM2.5 (μg/m³)": {
                    "breakpoints": [0, 12, 35.4, 55.4, 150.4, 250.4, 350.4, 500.4],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                },
                "PM10 (μg/m³)": {
                    "breakpoints": [0, 54, 154, 254, 354, 424, 504, 604],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                },
                "Ozone (ppb)": {
                    "breakpoints": [0, 54, 70, 85, 105, 200, 300, 400],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                },
                "NO2 (ppb)": {
                    "breakpoints": [0, 53, 100, 360, 649, 1249, 1649, 2049],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                },
                "SO2 (ppb)": {
                    "breakpoints": [0, 35, 75, 185, 304, 604, 804, 1004],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                },
                "CO (ppm)": {
                    "breakpoints": [0, 4.4, 9.4, 12.4, 15.4, 30.4, 40.4, 50.4],
                    "aqi_values": [0, 50, 100, 150, 200, 300, 400, 500]
                }
            }

            if pollutant in breakpoints:
                bp = breakpoints[pollutant]["breakpoints"]
                aqi_vals = breakpoints[pollutant]["aqi_values"]

                # Find the appropriate range
                for i in range(len(bp) - 1):
                    if bp[i] <= concentration <= bp[i + 1]:
                        # Linear interpolation
                        aqi = ((aqi_vals[i + 1] - aqi_vals[i]) / (bp[i + 1] - bp[i])) * (concentration - bp[i]) + \
                              aqi_vals[i]
                        break
                else:
                    aqi = 500  # Maximum AQI

                st.success(f"**Air Quality Index (AQI): {aqi:.0f}**")

                # AQI categories and health implications
                if aqi <= 50:
                    category = "Good"
                    color = "green"
                    health_msg = "Air quality is satisfactory for everyone"
                elif aqi <= 100:
                    category = "Moderate"
                    color = "yellow"
                    health_msg = "Acceptable for most people, sensitive individuals may experience minor issues"
                elif aqi <= 150:
                    category = "Unhealthy for Sensitive Groups"
                    color = "orange"
                    health_msg = "Sensitive groups may experience health effects"
                elif aqi <= 200:
                    category = "Unhealthy"
                    color = "red"
                    health_msg = "Everyone may experience health effects"
                elif aqi <= 300:
                    category = "Very Unhealthy"
                    color = "purple"
                    health_msg = "Health alert: everyone may experience serious health effects"
                else:
                    category = "Hazardous"
                    color = "maroon"
                    health_msg = "Emergency conditions: entire population likely to be affected"

                st.markdown(f"**Category:** <span style='color:{color}'>{category}</span>", unsafe_allow_html=True)
                st.write(f"**Health Implications:** {health_msg}")

                # Recommendations
                st.write("**Recommendations:**")
                if aqi <= 50:
                    st.write("✅ Enjoy outdoor activities")
                elif aqi <= 100:
                    st.write("⚠️ Sensitive individuals should consider limiting prolonged outdoor exertion")
                elif aqi <= 150:
                    st.write("⚠️ Sensitive groups should reduce outdoor activities")
                elif aqi <= 200:
                    st.write("🚨 Everyone should limit outdoor activities")
                else:
                    st.write("🚨 Avoid outdoor activities, stay indoors")

                # AQI scale visualization
                aqi_scale = [0, 50, 100, 150, 200, 300, 500]
                aqi_colors = ['green', 'yellow', 'orange', 'red', 'purple', 'maroon']
                aqi_labels = ['Good', 'Moderate', 'Unhealthy for Sensitive', 'Unhealthy', 'Very Unhealthy', 'Hazardous']

                fig = go.Figure()

                for i in range(len(aqi_scale) - 1):
                    fig.add_shape(
                        type="rect",
                        x0=aqi_scale[i], x1=aqi_scale[i + 1],
                        y0=0, y1=1,
                        fillcolor=aqi_colors[i],
                        opacity=0.7,
                        line_width=0
                    )

                # Mark current AQI
                fig.add_trace(go.Scatter(
                    x=[aqi], y=[0.5],
                    mode='markers',
                    marker=dict(size=15, color='black', symbol='diamond'),
                    name=f'Your AQI: {aqi:.0f}'
                ))

                fig.update_layout(
                    title="Air Quality Index Scale",
                    xaxis_title="AQI Value",
                    yaxis=dict(visible=False),
                    xaxis=dict(range=[0, 500]),
                    height=200
                )

                st.plotly_chart(fig, use_container_width=True)


def renewable_energy_calculator():
    st.subheader("Renewable Energy Calculator")

    energy_type = st.selectbox("Energy Type", [
        "Solar Panel System",
        "Wind Energy",
        "Hydroelectric Power",
        "Energy Storage (Battery)"
    ])

    if energy_type == "Solar Panel System":
        st.write("**Solar Panel System Calculator**")

        col1, col2 = st.columns(2)

        with col1:
            panel_wattage = st.number_input("Panel Wattage (W)", value=300, min_value=100, max_value=500)
            num_panels = st.number_input("Number of Panels", value=20, min_value=1, max_value=100)
            system_efficiency = st.slider("System Efficiency (%)", 75, 95, 85)

        with col2:
            location = st.selectbox("Location (Solar Irradiance)", [
                "Arizona (High - 7 kWh/m²/day)",
                "California (High - 6 kWh/m²/day)",
                "Texas (Medium - 5 kWh/m²/day)",
                "New York (Medium - 4 kWh/m²/day)",
                "Seattle (Low - 3 kWh/m²/day)",
                "Custom"
            ])

            if location == "Custom":
                solar_irradiance = st.number_input("Solar Irradiance (kWh/m²/day)", value=5.0, min_value=1.0,
                                                   max_value=8.0)
            else:
                irradiance_map = {
                    "Arizona (High - 7 kWh/m²/day)": 7.0,
                    "California (High - 6 kWh/m²/day)": 6.0,
                    "Texas (Medium - 5 kWh/m²/day)": 5.0,
                    "New York (Medium - 4 kWh/m²/day)": 4.0,
                    "Seattle (Low - 3 kWh/m²/day)": 3.0
                }
                solar_irradiance = irradiance_map[location]

        if st.button("Calculate Solar Output"):
            # System calculations
            total_capacity = panel_wattage * num_panels / 1000  # kW

            # Daily energy production
            daily_production = total_capacity * solar_irradiance * (system_efficiency / 100)

            # Annual production
            annual_production = daily_production * 365

            st.success(f"**System Capacity:** {total_capacity:.1f} kW")
            st.success(f"**Daily Energy Production:** {daily_production:.1f} kWh")
            st.success(f"**Annual Energy Production:** {annual_production:.0f} kWh")

            # Economic analysis
            st.write("**Economic Analysis:**")

            electricity_rate = st.number_input("Electricity Rate ($/kWh)", value=0.12, min_value=0.05, max_value=0.50)
            system_cost = st.number_input("System Cost ($)", value=int(total_capacity * 3000), min_value=1000)

            # Annual savings
            annual_savings = annual_production * electricity_rate

            # Payback period
            payback_period = system_cost / annual_savings

            # 25-year savings (typical warranty period)
            total_25_year_savings = annual_savings * 25 - system_cost

            st.write(f"**Annual Electricity Savings:** ${annual_savings:.0f}")
            st.write(f"**Simple Payback Period:** {payback_period:.1f} years")
            st.write(f"**25-Year Net Savings:** ${total_25_year_savings:.0f}")

            # Environmental impact
            st.write("**Environmental Impact:**")

            # Average CO2 emissions factor for electricity (lbs CO2/kWh)
            co2_factor = 0.92
            annual_co2_avoided = annual_production * co2_factor

            st.write(f"**Annual CO₂ Avoided:** {annual_co2_avoided:.0f} lbs")
            st.write(f"**25-Year CO₂ Avoided:** {annual_co2_avoided * 25 / 2000:.1f} tons")

            # Equivalent to trees planted
            trees_equivalent = annual_co2_avoided / 48  # 1 tree absorbs ~48 lbs CO2/year
            st.write(f"**Equivalent to planting:** {trees_equivalent:.0f} trees annually")

            # Monthly production chart
            months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

            # Seasonal variation (simplified)
            seasonal_factors = [0.7, 0.8, 0.9, 1.1, 1.2, 1.3,
                                1.3, 1.2, 1.1, 0.9, 0.7, 0.6]

            monthly_production = [daily_production * factor * 30 for factor in seasonal_factors]

            fig = go.Figure()
            fig.add_trace(go.Bar(x=months, y=monthly_production, name='Monthly Production'))
            fig.update_layout(
                title="Estimated Monthly Solar Production",
                xaxis_title="Month",
                yaxis_title="Energy Production (kWh)"
            )

            st.plotly_chart(fig, use_container_width=True)

    elif energy_type == "Wind Energy":
        st.write("**Wind Energy Calculator**")

        col1, col2 = st.columns(2)

        with col1:
            turbine_diameter = st.number_input("Turbine Diameter (m)", value=100.0, min_value=10.0, max_value=200.0)
            hub_height = st.number_input("Hub Height (m)", value=80.0, min_value=20.0, max_value=150.0)
            turbine_efficiency = st.slider("Turbine Efficiency (%)", 25, 45, 35)

        with col2:
            wind_speed = st.number_input("Average Wind Speed (m/s)", value=8.0, min_value=3.0, max_value=15.0)
            air_density = st.number_input("Air Density (kg/m³)", value=1.225, min_value=1.0, max_value=1.5)

        if st.button("Calculate Wind Power"):
            # Swept area
            radius = turbine_diameter / 2
            swept_area = math.pi * radius ** 2

            # Wind power calculation: P = 0.5 * ρ * A * v³ * Cp
            theoretical_power = 0.5 * air_density * swept_area * (wind_speed ** 3)
            actual_power = theoretical_power * (turbine_efficiency / 100) / 1000  # Convert to kW

            # Annual energy production (assuming 30% capacity factor)
            capacity_factor = 0.30
            annual_production = actual_power * 8760 * capacity_factor  # kWh/year

            st.success(f"**Swept Area:** {swept_area:.0f} m²")
            st.success(f"**Power Output:** {actual_power:.0f} kW")
            st.success(f"**Annual Energy Production:** {annual_production:.0f} kWh")

            # Wind speed analysis
            st.write("**Wind Speed Analysis:**")

            # Power vs wind speed
            wind_speeds = np.linspace(3, 15, 50)
            power_outputs = [0.5 * air_density * swept_area * (ws ** 3) * (turbine_efficiency / 100) / 1000
                             for ws in wind_speeds]

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=wind_speeds, y=power_outputs, mode='lines',
                                     name='Power Output'))
            fig.add_trace(go.Scatter(x=[wind_speed], y=[actual_power], mode='markers',
                                     marker=dict(size=10, color='red'),
                                     name=f'Current: {wind_speed} m/s'))

            fig.update_layout(
                title="Wind Turbine Power Curve",
                xaxis_title="Wind Speed (m/s)",
                yaxis_title="Power Output (kW)"
            )

            st.plotly_chart(fig, use_container_width=True)

            # Economic analysis
            st.write("**Economic Considerations:**")

            installation_cost = actual_power * 1500  # Rough estimate: $1500/kW
            annual_revenue = annual_production * 0.10  # Rough revenue estimate

            st.write(f"**Estimated Installation Cost:** ${installation_cost:,.0f}")
            st.write(f"**Estimated Annual Revenue:** ${annual_revenue:,.0f}")
            st.write(f"**Simple Payback Period:** {installation_cost / annual_revenue:.1f} years")
