import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from modules import (
    mathematics, algebra_geometry, trigonometry_calculus,
    statistics_probability, science_tools, biology_tools,
    earth_environmental, aiml_tools
)

# Configure the page
st.set_page_config(
    page_title="Scientific & Mathematical Tools Platform",
    page_icon="🧮",
    layout="wide"
)


def main():
    st.title("🧮 Scientific & Mathematical Tools Platform")
    st.markdown("**Comprehensive tools for mathematics, science, and data analysis**")

    # Sidebar navigation
    st.sidebar.title("Tool Categories")

    category = st.sidebar.selectbox(
        "Select Category:",
        [
            "🏠 Home",
            "🧮 Mathematics Tools",
            "📐 Algebra & Geometry",
            "📊 Trigonometry & Calculus",
            "📈 Statistics & Probability",
            "🔬 Science Tools",
            "🧬 Biology Tools",
            "🌍 Earth & Environmental",
            "🤖 AI/ML Math Tools"
        ]
    )

    # Main content area
    if category == "🏠 Home":
        show_home()
    elif category == "🧮 Mathematics Tools":
        mathematics.show_mathematics_tools()
    elif category == "📐 Algebra & Geometry":
        algebra_geometry.show_algebra_geometry_tools()
    elif category == "📊 Trigonometry & Calculus":
        trigonometry_calculus.show_trigonometry_calculus_tools()
    elif category == "📈 Statistics & Probability":
        statistics_probability.show_statistics_probability_tools()
    elif category == "🔬 Science Tools":
        science_tools.show_science_tools()
    elif category == "🧬 Biology Tools":
        biology_tools.show_biology_tools()
    elif category == "🌍 Earth & Environmental":
        earth_environmental.show_earth_environmental_tools()
    elif category == "🤖 AI/ML Math Tools":
        aiml_tools.show_aiml_tools()


def show_home():
    st.header("Welcome to the Scientific & Mathematical Tools Platform")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Available Tool Categories")
        st.markdown("""
        - **Mathematics Tools**: Basic/scientific calculators, unit converters, number systems
        - **Algebra & Geometry**: Expression simplifiers, equation solvers, shape calculators
        - **Trigonometry & Calculus**: Derivatives, integrals, limits, series
        - **Statistics & Probability**: Distributions, regression, hypothesis testing
        """)

    with col2:
        st.subheader("🔬 Science & Advanced Tools")
        st.markdown("""
        - **Science Tools**: Physics, chemistry, astronomy calculations
        - **Biology Tools**: DNA/RNA analysis, genetics, enzyme kinetics
        - **Earth & Environmental**: Climate analysis, geological calculations
        - **AI/ML Math Tools**: Machine learning algorithms, data analysis
        """)

    st.subheader("🚀 Getting Started")
    st.markdown("""
    1. Select a tool category from the sidebar
    2. Choose the specific tool you need
    3. Enter your input values
    4. View results and visualizations
    5. Export data if needed
    """)

    # Quick access buttons
    st.subheader("⚡ Quick Access")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("🧮 Basic Calculator", use_container_width=True):
            st.session_state['quick_access'] = 'calculator'
    with col2:
        if st.button("📊 Graph Plotter", use_container_width=True):
            st.session_state['quick_access'] = 'graph'
    with col3:
        if st.button("📈 Statistics", use_container_width=True):
            st.session_state['quick_access'] = 'stats'
    with col4:
        if st.button("🔬 Unit Converter", use_container_width=True):
            st.session_state['quick_access'] = 'converter'


if __name__ == "__main__":
    main()
