import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import scipy.stats as stats
from scipy import optimize
import math
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import seaborn as sns


def show_statistics_probability_tools():
    st.header("📈 Statistics & Probability Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Descriptive Statistics",
            "Probability Distributions",
            "Hypothesis Testing",
            "Regression Analysis",
            "Correlation & Covariance",
            "ANOVA Analysis",
            "Chi-Square Tests",
            "Confidence Intervals",
            "Data Visualization Tools"
        ]
    )

    if tool == "Descriptive Statistics":
        descriptive_statistics()
    elif tool == "Probability Distributions":
        probability_distributions()
    elif tool == "Hypothesis Testing":
        hypothesis_testing()
    elif tool == "Regression Analysis":
        regression_analysis()
    elif tool == "Correlation & Covariance":
        correlation_covariance()
    elif tool == "ANOVA Analysis":
        anova_analysis()
    elif tool == "Chi-Square Tests":
        chi_square_tests()
    elif tool == "Confidence Intervals":
        confidence_intervals()
    elif tool == "Data Visualization Tools":
        data_visualization_tools()


def descriptive_statistics():
    st.subheader("Descriptive Statistics Calculator")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        data_input = st.text_area(
            "Enter Data (comma-separated values)",
            value="23, 25, 28, 30, 32, 35, 38, 40, 42, 45, 48, 50, 52, 55, 58"
        )

        if st.button("Calculate Statistics"):
            try:
                data = np.array([float(x.strip()) for x in data_input.split(",")])
                calculate_and_display_stats(data)

            except ValueError:
                st.error("Please enter valid numeric values separated by commas")

    else:
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("**Data Preview:**")
            st.dataframe(df.head())

            numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

            if numeric_columns:
                selected_column = st.selectbox("Select Column for Analysis", numeric_columns)

                if st.button("Calculate Statistics"):
                    data = df[selected_column].dropna().values
                    calculate_and_display_stats(data, column_name=selected_column)
            else:
                st.error("No numeric columns found in the dataset")


def calculate_and_display_stats(data, column_name="Data"):
    st.write(f"**Statistical Summary for {column_name}:**")

    # Basic statistics
    col1, col2 = st.columns(2)

    with col1:
        st.write("**Central Tendency:**")
        st.write(f"Mean: {np.mean(data):.4f}")
        st.write(f"Median: {np.median(data):.4f}")
        st.write(f"Mode: {stats.mode(data)[0]:.4f}")

        st.write("**Dispersion:**")
        st.write(f"Standard Deviation: {np.std(data, ddof=1):.4f}")
        st.write(f"Variance: {np.var(data, ddof=1):.4f}")
        st.write(f"Range: {np.max(data) - np.min(data):.4f}")
        st.write(f"IQR: {np.percentile(data, 75) - np.percentile(data, 25):.4f}")

    with col2:
        st.write("**Shape:**")
        st.write(f"Skewness: {stats.skew(data):.4f}")
        st.write(f"Kurtosis: {stats.kurtosis(data):.4f}")

        st.write("**Position:**")
        st.write(f"Minimum: {np.min(data):.4f}")
        st.write(f"25th Percentile: {np.percentile(data, 25):.4f}")
        st.write(f"75th Percentile: {np.percentile(data, 75):.4f}")
        st.write(f"Maximum: {np.max(data):.4f}")
        st.write(f"Count: {len(data)}")

    # Visualizations
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Histogram", "Box Plot", "Q-Q Plot", "Data Points"),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )

    # Histogram
    fig.add_trace(
        go.Histogram(x=data, nbinsx=20, name="Histogram"),
        row=1, col=1
    )

    # Box Plot
    fig.add_trace(
        go.Box(y=data, name="Box Plot"),
        row=1, col=2
    )

    # Q-Q Plot
    qq_theoretical, qq_sample = stats.probplot(data, dist="norm")
    fig.add_trace(
        go.Scatter(x=qq_theoretical[0], y=qq_theoretical[1],
                   mode='lines', name='Theoretical Line'),
        row=2, col=1
    )
    fig.add_trace(
        go.Scatter(x=qq_theoretical[0], y=qq_sample,
                   mode='markers', name='Sample Data'),
        row=2, col=1
    )

    # Data Points
    fig.add_trace(
        go.Scatter(x=list(range(len(data))), y=data,
                   mode='markers+lines', name='Data Points'),
        row=2, col=2
    )

    fig.update_layout(height=600, showlegend=False, title=f"Statistical Analysis of {column_name}")
    st.plotly_chart(fig, use_container_width=True)


def probability_distributions():
    st.subheader("Probability Distributions")

    distribution = st.selectbox("Select Distribution", [
        "Normal", "Binomial", "Poisson", "Exponential",
        "Uniform", "Chi-Square", "T-Distribution", "F-Distribution"
    ])

    if distribution == "Normal":
        normal_distribution()
    elif distribution == "Binomial":
        binomial_distribution()
    elif distribution == "Poisson":
        poisson_distribution()
    elif distribution == "Exponential":
        exponential_distribution()
    elif distribution == "Uniform":
        uniform_distribution()
    elif distribution == "Chi-Square":
        chi_square_distribution()
    elif distribution == "T-Distribution":
        t_distribution()
    elif distribution == "F-Distribution":
        f_distribution()


def normal_distribution():
    st.write("**Normal Distribution N(μ, σ²)**")

    col1, col2 = st.columns(2)
    with col1:
        mu = st.number_input("Mean (μ)", value=0.0)
        sigma = st.number_input("Standard Deviation (σ)", value=1.0, min_value=0.1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Quantile", "Random Sample"])

        if calc_type in ["PDF", "CDF"]:
            x_value = st.number_input("x value", value=0.0)
        elif calc_type == "Quantile":
            p_value = st.number_input("Probability (0-1)", value=0.5, min_value=0.0, max_value=1.0)
        elif calc_type == "Random Sample":
            sample_size = st.number_input("Sample Size", value=100, min_value=1)

    if st.button("Calculate"):
        if calc_type == "PDF":
            result = stats.norm.pdf(x_value, mu, sigma)
            st.success(f"P(X = {x_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.norm.cdf(x_value, mu, sigma)
            st.success(f"P(X ≤ {x_value}) = {result:.6f}")
        elif calc_type == "Quantile":
            result = stats.norm.ppf(p_value, mu, sigma)
            st.success(f"Q({p_value}) = {result:.6f}")
        elif calc_type == "Random Sample":
            sample = stats.norm.rvs(mu, sigma, size=sample_size)
            st.write(f"**Random Sample (first 10 values):** {sample[:10]}")

            # Plot sample histogram vs theoretical PDF
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=sample, nbinsx=30, density=True, name="Sample"))

            x = np.linspace(sample.min(), sample.max(), 100)
            pdf = stats.norm.pdf(x, mu, sigma)
            fig.add_trace(go.Scatter(x=x, y=pdf, mode='lines', name="Theoretical PDF"))

            fig.update_layout(title="Sample vs Theoretical Distribution")
            st.plotly_chart(fig, use_container_width=True)

    # Always show the distribution plot
    x = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 1000)
    pdf = stats.norm.pdf(x, mu, sigma)
    cdf = stats.norm.cdf(x, mu, sigma)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF", "CDF"))

    fig.add_trace(go.Scatter(x=x, y=pdf, mode='lines', name='PDF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Normal Distribution N({mu}, {sigma}²)")
    st.plotly_chart(fig, use_container_width=True)


def binomial_distribution():
    st.write("**Binomial Distribution B(n, p)**")

    col1, col2 = st.columns(2)
    with col1:
        n = st.number_input("Number of trials (n)", value=10, min_value=1)
        p = st.number_input("Probability of success (p)", value=0.5, min_value=0.0, max_value=1.0)

    with col2:
        calc_type = st.selectbox("Calculation", ["PMF", "CDF", "Statistics"])

        if calc_type in ["PMF", "CDF"]:
            k_value = st.number_input("Number of successes (k)", value=5, min_value=0, max_value=n)

    if st.button("Calculate"):
        if calc_type == "PMF":
            result = stats.binom.pmf(k_value, n, p)
            st.success(f"P(X = {k_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.binom.cdf(k_value, n, p)
            st.success(f"P(X ≤ {k_value}) = {result:.6f}")
        elif calc_type == "Statistics":
            mean = n * p
            variance = n * p * (1 - p)
            std = math.sqrt(variance)
            st.success(f"Mean: {mean:.4f}")
            st.success(f"Variance: {variance:.4f}")
            st.success(f"Standard Deviation: {std:.4f}")

    # Plot distribution
    k_values = np.arange(0, n + 1)
    pmf = stats.binom.pmf(k_values, n, p)
    cdf = stats.binom.cdf(k_values, n, p)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PMF", "CDF"))

    fig.add_trace(go.Bar(x=k_values, y=pmf, name='PMF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=k_values, y=cdf, mode='lines+markers', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Binomial Distribution B({n}, {p})")
    st.plotly_chart(fig, use_container_width=True)


def poisson_distribution():
    st.write("**Poisson Distribution Pois(λ)**")

    col1, col2 = st.columns(2)
    with col1:
        lam = st.number_input("Rate parameter (λ)", value=3.0, min_value=0.1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PMF", "CDF", "Statistics"])

        if calc_type in ["PMF", "CDF"]:
            k_value = st.number_input("Number of events (k)", value=3, min_value=0)

    if st.button("Calculate"):
        if calc_type == "PMF":
            result = stats.poisson.pmf(k_value, lam)
            st.success(f"P(X = {k_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.poisson.cdf(k_value, lam)
            st.success(f"P(X ≤ {k_value}) = {result:.6f}")
        elif calc_type == "Statistics":
            st.success(f"Mean: {lam:.4f}")
            st.success(f"Variance: {lam:.4f}")
            st.success(f"Standard Deviation: {math.sqrt(lam):.4f}")

    # Plot distribution
    k_max = int(lam + 4 * math.sqrt(lam))
    k_values = np.arange(0, k_max + 1)
    pmf = stats.poisson.pmf(k_values, lam)
    cdf = stats.poisson.cdf(k_values, lam)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PMF", "CDF"))

    fig.add_trace(go.Bar(x=k_values, y=pmf, name='PMF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=k_values, y=cdf, mode='lines+markers', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Poisson Distribution Pois({lam})")
    st.plotly_chart(fig, use_container_width=True)


def exponential_distribution():
    st.write("**Exponential Distribution Exp(λ)**")

    col1, col2 = st.columns(2)
    with col1:
        lam = st.number_input("Rate parameter (λ)", value=1.0, min_value=0.1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Quantile", "Statistics"])

        if calc_type in ["PDF", "CDF"]:
            x_value = st.number_input("x value", value=1.0, min_value=0.0)
        elif calc_type == "Quantile":
            p_value = st.number_input("Probability (0-1)", value=0.5, min_value=0.0, max_value=1.0)

    if st.button("Calculate"):
        if calc_type == "PDF":
            result = stats.expon.pdf(x_value, scale=1 / lam)
            st.success(f"f({x_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.expon.cdf(x_value, scale=1 / lam)
            st.success(f"P(X ≤ {x_value}) = {result:.6f}")
        elif calc_type == "Quantile":
            result = stats.expon.ppf(p_value, scale=1 / lam)
            st.success(f"Q({p_value}) = {result:.6f}")
        elif calc_type == "Statistics":
            mean = 1 / lam
            variance = 1 / (lam ** 2)
            std = 1 / lam
            st.success(f"Mean: {mean:.4f}")
            st.success(f"Variance: {variance:.4f}")
            st.success(f"Standard Deviation: {std:.4f}")

    # Plot distribution
    x = np.linspace(0, 5 / lam, 1000)
    pdf = stats.expon.pdf(x, scale=1 / lam)
    cdf = stats.expon.cdf(x, scale=1 / lam)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF", "CDF"))

    fig.add_trace(go.Scatter(x=x, y=pdf, mode='lines', name='PDF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Exponential Distribution Exp({lam})")
    st.plotly_chart(fig, use_container_width=True)


def uniform_distribution():
    st.write("**Uniform Distribution U(a, b)**")

    col1, col2 = st.columns(2)
    with col1:
        a = st.number_input("Lower bound (a)", value=0.0)
        b = st.number_input("Upper bound (b)", value=1.0)

        if b <= a:
            st.error("Upper bound must be greater than lower bound")
            return

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Statistics"])

        if calc_type in ["PDF", "CDF"]:
            x_value = st.number_input("x value", value=0.5)

    if st.button("Calculate"):
        if calc_type == "PDF":
            if a <= x_value <= b:
                result = 1 / (b - a)
            else:
                result = 0
            st.success(f"f({x_value}) = {result:.6f}")
        elif calc_type == "CDF":
            if x_value < a:
                result = 0
            elif x_value > b:
                result = 1
            else:
                result = (x_value - a) / (b - a)
            st.success(f"P(X ≤ {x_value}) = {result:.6f}")
        elif calc_type == "Statistics":
            mean = (a + b) / 2
            variance = (b - a) ** 2 / 12
            std = math.sqrt(variance)
            st.success(f"Mean: {mean:.4f}")
            st.success(f"Variance: {variance:.4f}")
            st.success(f"Standard Deviation: {std:.4f}")

    # Plot distribution
    x = np.linspace(a - 0.5 * (b - a), b + 0.5 * (b - a), 1000)
    pdf = stats.uniform.pdf(x, a, b - a)
    cdf = stats.uniform.cdf(x, a, b - a)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF", "CDF"))

    fig.add_trace(go.Scatter(x=x, y=pdf, mode='lines', name='PDF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Uniform Distribution U({a}, {b})")
    st.plotly_chart(fig, use_container_width=True)


def chi_square_distribution():
    st.write("**Chi-Square Distribution χ²(k)**")

    col1, col2 = st.columns(2)
    with col1:
        df = st.number_input("Degrees of freedom (k)", value=5, min_value=1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Critical Value", "Statistics"])

        if calc_type in ["PDF", "CDF"]:
            x_value = st.number_input("x value", value=5.0, min_value=0.0)
        elif calc_type == "Critical Value":
            alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)

    if st.button("Calculate"):
        if calc_type == "PDF":
            result = stats.chi2.pdf(x_value, df)
            st.success(f"f({x_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.chi2.cdf(x_value, df)
            st.success(f"P(X ≤ {x_value}) = {result:.6f}")
        elif calc_type == "Critical Value":
            result = stats.chi2.ppf(1 - alpha, df)
            st.success(f"χ²({df}, {alpha}) = {result:.6f}")
        elif calc_type == "Statistics":
            mean = df
            variance = 2 * df
            std = math.sqrt(variance)
            st.success(f"Mean: {mean:.4f}")
            st.success(f"Variance: {variance:.4f}")
            st.success(f"Standard Deviation: {std:.4f}")

    # Plot distribution
    x = np.linspace(0, df + 4 * math.sqrt(2 * df), 1000)
    pdf = stats.chi2.pdf(x, df)
    cdf = stats.chi2.cdf(x, df)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF", "CDF"))

    fig.add_trace(go.Scatter(x=x, y=pdf, mode='lines', name='PDF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Chi-Square Distribution χ²({df})")
    st.plotly_chart(fig, use_container_width=True)


def t_distribution():
    st.write("**Student's t-Distribution t(ν)**")

    col1, col2 = st.columns(2)
    with col1:
        df = st.number_input("Degrees of freedom (ν)", value=10, min_value=1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Critical Value", "Statistics"])

        if calc_type in ["PDF", "CDF"]:
            t_value = st.number_input("t value", value=0.0)
        elif calc_type == "Critical Value":
            alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
            tail = st.selectbox("Tail", ["Two-tailed", "One-tailed"])

    if st.button("Calculate"):
        if calc_type == "PDF":
            result = stats.t.pdf(t_value, df)
            st.success(f"f({t_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.t.cdf(t_value, df)
            st.success(f"P(T ≤ {t_value}) = {result:.6f}")
        elif calc_type == "Critical Value":
            if tail == "Two-tailed":
                result = stats.t.ppf(1 - alpha / 2, df)
                st.success(f"t({df}, {alpha / 2}) = ±{result:.6f}")
            else:
                result = stats.t.ppf(1 - alpha, df)
                st.success(f"t({df}, {alpha}) = {result:.6f}")
        elif calc_type == "Statistics":
            if df > 1:
                mean = 0
                if df > 2:
                    variance = df / (df - 2)
                    std = math.sqrt(variance)
                    st.success(f"Mean: {mean:.4f}")
                    st.success(f"Variance: {variance:.4f}")
                    st.success(f"Standard Deviation: {std:.4f}")
                else:
                    st.success(f"Mean: {mean:.4f}")
                    st.success("Variance: undefined (df ≤ 2)")
            else:
                st.success("Mean: undefined (df ≤ 1)")

    # Plot distribution
    t = np.linspace(-4, 4, 1000)
    pdf = stats.t.pdf(t, df)
    cdf = stats.t.cdf(t, df)

    # Compare with normal distribution
    normal_pdf = stats.norm.pdf(t, 0, 1)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF vs Normal", "CDF"))

    fig.add_trace(go.Scatter(x=t, y=pdf, mode='lines', name=f't({df})'), row=1, col=1)
    fig.add_trace(go.Scatter(x=t, y=normal_pdf, mode='lines', name='Normal(0,1)', line=dict(dash='dash')), row=1, col=1)
    fig.add_trace(go.Scatter(x=t, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"Student's t-Distribution t({df})")
    st.plotly_chart(fig, use_container_width=True)


def f_distribution():
    st.write("**F-Distribution F(d₁, d₂)**")

    col1, col2 = st.columns(2)
    with col1:
        df1 = st.number_input("Numerator df (d₁)", value=5, min_value=1)
        df2 = st.number_input("Denominator df (d₂)", value=10, min_value=1)

    with col2:
        calc_type = st.selectbox("Calculation", ["PDF", "CDF", "Critical Value", "Statistics"])

        if calc_type in ["PDF", "CDF"]:
            f_value = st.number_input("F value", value=1.0, min_value=0.0)
        elif calc_type == "Critical Value":
            alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)

    if st.button("Calculate"):
        if calc_type == "PDF":
            result = stats.f.pdf(f_value, df1, df2)
            st.success(f"f({f_value}) = {result:.6f}")
        elif calc_type == "CDF":
            result = stats.f.cdf(f_value, df1, df2)
            st.success(f"P(F ≤ {f_value}) = {result:.6f}")
        elif calc_type == "Critical Value":
            result = stats.f.ppf(1 - alpha, df1, df2)
            st.success(f"F({df1}, {df2}, {alpha}) = {result:.6f}")
        elif calc_type == "Statistics":
            if df2 > 2:
                mean = df2 / (df2 - 2)
                if df2 > 4:
                    variance = (2 * df2 ** 2 * (df1 + df2 - 2)) / (df1 * (df2 - 2) ** 2 * (df2 - 4))
                    std = math.sqrt(variance)
                    st.success(f"Mean: {mean:.4f}")
                    st.success(f"Variance: {variance:.4f}")
                    st.success(f"Standard Deviation: {std:.4f}")
                else:
                    st.success(f"Mean: {mean:.4f}")
                    st.success("Variance: undefined (df₂ ≤ 4)")
            else:
                st.success("Mean: undefined (df₂ ≤ 2)")

    # Plot distribution
    f_vals = np.linspace(0, 5, 1000)
    pdf = stats.f.pdf(f_vals, df1, df2)
    cdf = stats.f.cdf(f_vals, df1, df2)

    fig = make_subplots(rows=1, cols=2, subplot_titles=("PDF", "CDF"))

    fig.add_trace(go.Scatter(x=f_vals, y=pdf, mode='lines', name='PDF'), row=1, col=1)
    fig.add_trace(go.Scatter(x=f_vals, y=cdf, mode='lines', name='CDF'), row=1, col=2)

    fig.update_layout(title=f"F-Distribution F({df1}, {df2})")
    st.plotly_chart(fig, use_container_width=True)


def hypothesis_testing():
    st.subheader("Hypothesis Testing")

    test_type = st.selectbox("Test Type", [
        "One Sample t-test",
        "Two Sample t-test",
        "Paired t-test",
        "One Sample z-test",
        "Two Sample z-test",
        "Proportion Test"
    ])

    if test_type == "One Sample t-test":
        one_sample_t_test()
    elif test_type == "Two Sample t-test":
        two_sample_t_test()
    elif test_type == "Paired t-test":
        paired_t_test()
    elif test_type == "One Sample z-test":
        one_sample_z_test()
    elif test_type == "Two Sample z-test":
        two_sample_z_test()
    elif test_type == "Proportion Test":
        proportion_test()


def one_sample_t_test():
    st.write("**One Sample t-test**")

    col1, col2 = st.columns(2)

    with col1:
        data_input = st.text_area(
            "Sample Data (comma-separated)",
            value="12, 15, 18, 16, 17, 19, 15, 16, 18, 14"
        )
        hypothesized_mean = st.number_input("Hypothesized mean (μ₀)", value=15.0)

    with col2:
        alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
        alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if st.button("Perform t-test"):
        try:
            data = np.array([float(x.strip()) for x in data_input.split(",")])

            # Perform t-test
            t_stat, p_value = stats.ttest_1samp(data, hypothesized_mean)

            # Calculate degrees of freedom
            df = len(data) - 1

            # Adjust p-value for one-sided tests
            if alternative == "greater":
                p_value = p_value / 2 if t_stat > 0 else 1 - p_value / 2
            elif alternative == "less":
                p_value = p_value / 2 if t_stat < 0 else 1 - p_value / 2

            # Critical value
            if alternative == "two-sided":
                critical_value = stats.t.ppf(1 - alpha / 2, df)
                critical_region = f"t < -{critical_value:.4f} or t > {critical_value:.4f}"
            elif alternative == "greater":
                critical_value = stats.t.ppf(1 - alpha, df)
                critical_region = f"t > {critical_value:.4f}"
            else:  # less
                critical_value = stats.t.ppf(alpha, df)
                critical_region = f"t < {critical_value:.4f}"

            # Results
            st.write("**Test Results:**")
            st.write(f"Sample mean: {np.mean(data):.4f}")
            st.write(f"Sample std: {np.std(data, ddof=1):.4f}")
            st.write(f"t-statistic: {t_stat:.4f}")
            st.write(f"p-value: {p_value:.6f}")
            st.write(f"Degrees of freedom: {df}")
            st.write(f"Critical region: {critical_region}")

            # Decision
            if p_value < alpha:
                st.success(f"Reject H₀ at α = {alpha} level")
                st.success("There is significant evidence against the null hypothesis")
            else:
                st.info(f"Fail to reject H₀ at α = {alpha} level")
                st.info("There is insufficient evidence against the null hypothesis")

        except ValueError:
            st.error("Please enter valid numeric values")


def two_sample_t_test():
    st.write("**Two Sample t-test**")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Sample 1")
        data1_input = st.text_area(
            "Data (comma-separated)",
            value="12, 15, 18, 16, 17, 19, 15, 16, 18, 14",
            key="data1"
        )

    with col2:
        st.write("Sample 2")
        data2_input = st.text_area(
            "Data (comma-separated)",
            value="14, 17, 20, 18, 19, 21, 17, 18, 20, 16",
            key="data2"
        )

    equal_var = st.checkbox("Assume equal variances", value=True)
    alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
    alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if st.button("Perform Two Sample t-test"):
        try:
            data1 = np.array([float(x.strip()) for x in data1_input.split(",")])
            data2 = np.array([float(x.strip()) for x in data2_input.split(",")])

            # Perform t-test
            t_stat, p_value = stats.ttest_ind(data1, data2, equal_var=equal_var, alternative=alternative)

            # Calculate degrees of freedom
            if equal_var:
                df = len(data1) + len(data2) - 2
            else:
                # Welch's t-test df
                s1_sq = np.var(data1, ddof=1)
                s2_sq = np.var(data2, ddof=1)
                n1, n2 = len(data1), len(data2)
                df = (s1_sq / n1 + s2_sq / n2) ** 2 / ((s1_sq / n1) ** 2 / (n1 - 1) + (s2_sq / n2) ** 2 / (n2 - 1))

            st.write("**Test Results:**")
            st.write(f"Sample 1 mean: {np.mean(data1):.4f}")
            st.write(f"Sample 1 std: {np.std(data1, ddof=1):.4f}")
            st.write(f"Sample 2 mean: {np.mean(data2):.4f}")
            st.write(f"Sample 2 std: {np.std(data2, ddof=1):.4f}")
            st.write(f"t-statistic: {t_stat:.4f}")
            st.write(f"p-value: {p_value:.6f}")
            st.write(f"Degrees of freedom: {df:.2f}")

            # Decision
            if p_value < alpha:
                st.success(f"Reject H₀ at α = {alpha} level")
                st.success("There is a significant difference between the means")
            else:
                st.info(f"Fail to reject H₀ at α = {alpha} level")
                st.info("There is no significant difference between the means")

        except ValueError:
            st.error("Please enter valid numeric values")


def paired_t_test():
    st.write("**Paired t-test**")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Before")
        before_input = st.text_area(
            "Data (comma-separated)",
            value="85, 90, 88, 92, 86, 89, 87, 91, 88, 90",
            key="before"
        )

    with col2:
        st.write("After")
        after_input = st.text_area(
            "Data (comma-separated)",
            value="88, 92, 90, 95, 89, 92, 90, 94, 91, 93",
            key="after"
        )

    alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
    alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if st.button("Perform Paired t-test"):
        try:
            before = np.array([float(x.strip()) for x in before_input.split(",")])
            after = np.array([float(x.strip()) for x in after_input.split(",")])

            if len(before) != len(after):
                st.error("Before and After samples must have the same length")
                return

            # Calculate differences
            differences = after - before

            # Perform paired t-test
            t_stat, p_value = stats.ttest_rel(after, before, alternative=alternative)

            df = len(differences) - 1

            st.write("**Test Results:**")
            st.write(f"Mean difference (After - Before): {np.mean(differences):.4f}")
            st.write(f"Standard deviation of differences: {np.std(differences, ddof=1):.4f}")
            st.write(f"t-statistic: {t_stat:.4f}")
            st.write(f"p-value: {p_value:.6f}")
            st.write(f"Degrees of freedom: {df}")

            # Decision
            if p_value < alpha:
                st.success(f"Reject H₀ at α = {alpha} level")
                st.success("There is a significant difference between paired observations")
            else:
                st.info(f"Fail to reject H₀ at α = {alpha} level")
                st.info("There is no significant difference between paired observations")

            # Plot differences
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=differences, nbinsx=10, name="Differences"))
            fig.add_vline(x=np.mean(differences), line_dash="dash", line_color="red",
                          annotation_text=f"Mean: {np.mean(differences):.4f}")
            fig.update_layout(title="Distribution of Differences", xaxis_title="Difference", yaxis_title="Frequency")
            st.plotly_chart(fig, use_container_width=True)

        except ValueError:
            st.error("Please enter valid numeric values")


def one_sample_z_test():
    st.write("**One Sample z-test**")

    col1, col2 = st.columns(2)

    with col1:
        sample_mean = st.number_input("Sample mean", value=52.0)
        population_mean = st.number_input("Population mean (μ₀)", value=50.0)
        population_std = st.number_input("Population standard deviation (σ)", value=5.0, min_value=0.1)
        sample_size = st.number_input("Sample size (n)", value=30, min_value=1)

    with col2:
        alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
        alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if st.button("Perform z-test"):
        # Calculate z-statistic
        z_stat = (sample_mean - population_mean) / (population_std / math.sqrt(sample_size))

        # Calculate p-value
        if alternative == "two-sided":
            p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
            critical_value = stats.norm.ppf(1 - alpha / 2)
            critical_region = f"z < -{critical_value:.4f} or z > {critical_value:.4f}"
        elif alternative == "greater":
            p_value = 1 - stats.norm.cdf(z_stat)
            critical_value = stats.norm.ppf(1 - alpha)
            critical_region = f"z > {critical_value:.4f}"
        else:  # less
            p_value = stats.norm.cdf(z_stat)
            critical_value = stats.norm.ppf(alpha)
            critical_region = f"z < {critical_value:.4f}"

        st.write("**Test Results:**")
        st.write(f"z-statistic: {z_stat:.4f}")
        st.write(f"p-value: {p_value:.6f}")
        st.write(f"Critical region: {critical_region}")
        st.write(f"Standard error: {population_std / math.sqrt(sample_size):.4f}")

        # Decision
        if p_value < alpha:
            st.success(f"Reject H₀ at α = {alpha} level")
            st.success("There is significant evidence against the null hypothesis")
        else:
            st.info(f"Fail to reject H₀ at α = {alpha} level")
            st.info("There is insufficient evidence against the null hypothesis")


def two_sample_z_test():
    st.write("**Two Sample z-test**")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Sample 1")
        mean1 = st.number_input("Mean 1", value=52.0)
        std1 = st.number_input("Standard deviation 1", value=5.0, min_value=0.1)
        n1 = st.number_input("Sample size 1", value=30, min_value=1)

    with col2:
        st.write("Sample 2")
        mean2 = st.number_input("Mean 2", value=48.0)
        std2 = st.number_input("Standard deviation 2", value=6.0, min_value=0.1)
        n2 = st.number_input("Sample size 2", value=35, min_value=1)

    alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
    alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if st.button("Perform Two Sample z-test"):
        # Calculate z-statistic
        se = math.sqrt((std1 ** 2 / n1) + (std2 ** 2 / n2))
        z_stat = (mean1 - mean2) / se

        # Calculate p-value
        if alternative == "two-sided":
            p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
        elif alternative == "greater":
            p_value = 1 - stats.norm.cdf(z_stat)
        else:  # less
            p_value = stats.norm.cdf(z_stat)

        st.write("**Test Results:**")
        st.write(f"Difference in means: {mean1 - mean2:.4f}")
        st.write(f"Standard error: {se:.4f}")
        st.write(f"z-statistic: {z_stat:.4f}")
        st.write(f"p-value: {p_value:.6f}")

        # Decision
        if p_value < alpha:
            st.success(f"Reject H₀ at α = {alpha} level")
            st.success("There is a significant difference between the means")
        else:
            st.info(f"Fail to reject H₀ at α = {alpha} level")
            st.info("There is no significant difference between the means")


def proportion_test():
    st.write("**One Sample Proportion Test**")

    col1, col2 = st.columns(2)

    with col1:
        x = st.number_input("Number of successes", value=45, min_value=0)
        n = st.number_input("Sample size", value=100, min_value=1)
        p0 = st.number_input("Hypothesized proportion (p₀)", value=0.5, min_value=0.0, max_value=1.0)

    with col2:
        alpha = st.number_input("Significance level (α)", value=0.05, min_value=0.001, max_value=0.5)
        alternative = st.selectbox("Alternative hypothesis", ["two-sided", "greater", "less"])

    if x > n:
        st.error("Number of successes cannot exceed sample size")
        return

    if st.button("Perform Proportion Test"):
        # Sample proportion
        p_hat = x / n

        # Check normal approximation conditions
        if n * p0 >= 5 and n * (1 - p0) >= 5:
            # Calculate z-statistic
            se = math.sqrt(p0 * (1 - p0) / n)
            z_stat = (p_hat - p0) / se

            # Calculate p-value
            if alternative == "two-sided":
                p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
            elif alternative == "greater":
                p_value = 1 - stats.norm.cdf(z_stat)
            else:  # less
                p_value = stats.norm.cdf(z_stat)

            st.write("**Test Results:**")
            st.write(f"Sample proportion: {p_hat:.4f}")
            st.write(f"Standard error: {se:.4f}")
            st.write(f"z-statistic: {z_stat:.4f}")
            st.write(f"p-value: {p_value:.6f}")

            # Decision
            if p_value < alpha:
                st.success(f"Reject H₀ at α = {alpha} level")
                st.success("There is significant evidence against the null hypothesis")
            else:
                st.info(f"Fail to reject H₀ at α = {alpha} level")
                st.info("There is insufficient evidence against the null hypothesis")

        else:
            st.error("Normal approximation conditions not met (np₀ ≥ 5 and n(1-p₀) ≥ 5)")


def regression_analysis():
    st.subheader("Regression Analysis")

    analysis_type = st.selectbox("Analysis Type", [
        "Linear Regression",
        "Polynomial Regression",
        "Multiple Linear Regression"
    ])

    if analysis_type == "Linear Regression":
        linear_regression()
    elif analysis_type == "Polynomial Regression":
        polynomial_regression()
    elif analysis_type == "Multiple Linear Regression":
        multiple_linear_regression()


def linear_regression():
    st.write("**Simple Linear Regression**")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        col1, col2 = st.columns(2)

        with col1:
            x_input = st.text_area("X values (comma-separated)", value="1, 2, 3, 4, 5, 6, 7, 8, 9, 10")
        with col2:
            y_input = st.text_area("Y values (comma-separated)", value="2, 4, 6, 8, 10, 12, 14, 16, 18, 20")

        if st.button("Perform Regression"):
            try:
                x = np.array([float(val.strip()) for val in x_input.split(",")])
                y = np.array([float(val.strip()) for val in y_input.split(",")])

                if len(x) != len(y):
                    st.error("X and Y must have the same number of values")
                    return

                perform_linear_regression_analysis(x, y)

            except ValueError:
                st.error("Please enter valid numeric values")

    else:
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("**Data Preview:**")
            st.dataframe(df.head())

            numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

            if len(numeric_columns) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    x_column = st.selectbox("X variable", numeric_columns)
                with col2:
                    y_column = st.selectbox("Y variable", [col for col in numeric_columns if col != x_column])

                if st.button("Perform Regression"):
                    x = df[x_column].dropna().values
                    y = df[y_column].dropna().values

                    # Remove rows where either x or y is NaN
                    mask = ~(np.isnan(x) | np.isnan(y))
                    x, y = x[mask], y[mask]

                    perform_linear_regression_analysis(x, y, x_column, y_column)
            else:
                st.error("Need at least 2 numeric columns for regression")


def perform_linear_regression_analysis(x, y, x_name="X", y_name="Y"):
    # Perform linear regression
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)

    # Predictions
    y_pred = slope * x + intercept

    # Calculate additional statistics
    n = len(x)
    df = n - 2  # degrees of freedom

    # Sum of squares
    ss_res = np.sum((y - y_pred) ** 2)  # Residual sum of squares
    ss_tot = np.sum((y - np.mean(y)) ** 2)  # Total sum of squares

    # R-squared
    r_squared = r_value ** 2

    # Standard error of estimate
    s_yx = math.sqrt(ss_res / df)

    # Display results
    st.write("**Regression Results:**")
    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**Equation:** {y_name} = {slope:.4f}{x_name} + {intercept:.4f}")
        st.write(f"**Slope (β₁):** {slope:.6f}")
        st.write(f"**Intercept (β₀):** {intercept:.6f}")
        st.write(f"**Correlation coefficient (r):** {r_value:.6f}")
        st.write(f"**R-squared:** {r_squared:.6f}")

    with col2:
        st.write(f"**Standard error:** {std_err:.6f}")
        st.write(f"**p-value:** {p_value:.6e}")
        st.write(f"**Standard error of estimate:** {s_yx:.6f}")
        st.write(f"**Sample size:** {n}")
        st.write(f"**Degrees of freedom:** {df}")

    # Significance test for slope
    t_stat = slope / std_err
    t_critical = stats.t.ppf(0.975, df)  # for α = 0.05

    st.write("**Significance Test for Slope:**")
    st.write(f"t-statistic: {t_stat:.6f}")
    st.write(f"t-critical (α=0.05): ±{t_critical:.6f}")

    if abs(t_stat) > t_critical:
        st.success("The slope is statistically significant (p < 0.05)")
    else:
        st.info("The slope is not statistically significant (p ≥ 0.05)")

    # Create plots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Scatter Plot with Regression Line", "Residuals vs Fitted",
                        "Normal Q-Q Plot of Residuals", "Residuals vs Order"),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )

    # Scatter plot with regression line
    fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data'), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=y_pred, mode='lines', name='Regression Line'), row=1, col=1)

    # Residuals vs fitted
    residuals = y - y_pred
    fig.add_trace(go.Scatter(x=y_pred, y=residuals, mode='markers', name='Residuals'), row=1, col=2)
    fig.add_hline(y=0, row=1, col=2, line_dash="dash", line_color="red")

    # Q-Q plot of residuals
    qq_theoretical, qq_sample = stats.probplot(residuals, dist="norm")
    fig.add_trace(go.Scatter(x=qq_theoretical[0], y=qq_sample, mode='markers', name='Q-Q'), row=2, col=1)
    fig.add_trace(go.Scatter(x=qq_theoretical[0], y=qq_theoretical[1], mode='lines', name='Theoretical'), row=2, col=1)

    # Residuals vs order
    fig.add_trace(go.Scatter(x=list(range(len(residuals))), y=residuals, mode='markers', name='Residuals vs Order'),
                  row=2, col=2)
    fig.add_hline(y=0, row=2, col=2, line_dash="dash", line_color="red")

    fig.update_layout(height=600, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    # Prediction tool
    st.write("**Make Predictions:**")
    x_predict = st.number_input(f"Enter {x_name} value for prediction:", value=float(np.mean(x)))

    if st.button("Predict"):
        y_predict = slope * x_predict + intercept

        # Calculate prediction interval
        x_mean = np.mean(x)
        ss_x = np.sum((x - x_mean) ** 2)

        # Standard error of prediction
        se_pred = s_yx * math.sqrt(1 + 1 / n + (x_predict - x_mean) ** 2 / ss_x)

        # 95% prediction interval
        t_val = stats.t.ppf(0.975, df)
        margin = t_val * se_pred

        st.success(f"**Predicted {y_name}:** {y_predict:.4f}")
        st.success(f"**95% Prediction Interval:** ({y_predict - margin:.4f}, {y_predict + margin:.4f})")


def polynomial_regression():
    st.write("**Polynomial Regression**")

    col1, col2 = st.columns(2)

    with col1:
        x_input = st.text_area("X values (comma-separated)",
                               value="0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10")
        y_input = st.text_area("Y values (comma-separated)",
                               value="1, 2, 5, 10, 17, 26, 37, 50, 65, 82, 101")

    with col2:
        degree = st.number_input("Polynomial degree", value=2, min_value=1, max_value=10)

    if st.button("Perform Polynomial Regression"):
        try:
            x = np.array([float(val.strip()) for val in x_input.split(",")])
            y = np.array([float(val.strip()) for val in y_input.split(",")])

            if len(x) != len(y):
                st.error("X and Y must have the same number of values")
                return

            if len(x) <= degree:
                st.error(f"Need more than {degree} data points for degree {degree} polynomial")
                return

            # Fit polynomial
            coefficients = np.polyfit(x, y, degree)
            poly = np.poly1d(coefficients)

            # Predictions
            y_pred = poly(x)

            # Calculate R-squared
            ss_res = np.sum((y - y_pred) ** 2)
            ss_tot = np.sum((y - np.mean(y)) ** 2)
            r_squared = 1 - (ss_res / ss_tot)

            # Display equation
            equation_parts = []
            for i, coeff in enumerate(coefficients):
                power = degree - i
                if power == 0:
                    equation_parts.append(f"{coeff:.4f}")
                elif power == 1:
                    equation_parts.append(f"{coeff:.4f}x")
                else:
                    equation_parts.append(f"{coeff:.4f}x^{power}")

            equation = " + ".join(equation_parts).replace("+ -", "- ")

            st.write(f"**Polynomial Equation (degree {degree}):**")
            st.write(f"y = {equation}")
            st.write(f"**R-squared:** {r_squared:.6f}")

            # Plot
            x_smooth = np.linspace(x.min(), x.max(), 100)
            y_smooth = poly(x_smooth)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data'))
            fig.add_trace(go.Scatter(x=x_smooth, y=y_smooth, mode='lines', name=f'Polynomial (degree {degree})'))

            fig.update_layout(
                title="Polynomial Regression",
                xaxis_title="X",
                yaxis_title="Y"
            )

            st.plotly_chart(fig, use_container_width=True)

            # Residuals plot
            residuals = y - y_pred
            fig_resid = go.Figure()
            fig_resid.add_trace(go.Scatter(x=y_pred, y=residuals, mode='markers'))
            fig_resid.add_hline(y=0, line_dash="dash", line_color="red")
            fig_resid.update_layout(title="Residuals vs Fitted", xaxis_title="Fitted Values", yaxis_title="Residuals")

            st.plotly_chart(fig_resid, use_container_width=True)

        except ValueError:
            st.error("Please enter valid numeric values")


def multiple_linear_regression():
    st.write("**Multiple Linear Regression**")
    st.write("Upload a CSV file with multiple variables for analysis")

    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("**Data Preview:**")
        st.dataframe(df.head())

        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

        if len(numeric_columns) >= 3:
            y_column = st.selectbox("Dependent variable (Y)", numeric_columns)
            x_columns = st.multiselect("Independent variables (X)",
                                       [col for col in numeric_columns if col != y_column])

            if len(x_columns) >= 1 and st.button("Perform Multiple Regression"):
                # Prepare data
                y = df[y_column].values
                X = df[x_columns].values

                # Remove rows with NaN values
                mask = ~(np.isnan(y) | np.isnan(X).any(axis=1))
                y = y[mask]
                X = X[mask]

                # Fit model
                reg = LinearRegression()
                reg.fit(X, y)

                # Predictions
                y_pred = reg.predict(X)

                # Calculate statistics
                n = len(y)
                k = len(x_columns)

                # R-squared
                ss_res = np.sum((y - y_pred) ** 2)
                ss_tot = np.sum((y - np.mean(y)) ** 2)
                r_squared = 1 - (ss_res / ss_tot)

                # Adjusted R-squared
                adj_r_squared = 1 - (1 - r_squared) * (n - 1) / (n - k - 1)

                # Standard error
                mse = ss_res / (n - k - 1)
                std_error = math.sqrt(mse)

                st.write("**Regression Results:**")
                st.write(f"**R-squared:** {r_squared:.6f}")
                st.write(f"**Adjusted R-squared:** {adj_r_squared:.6f}")
                st.write(f"**Standard Error:** {std_error:.6f}")
                st.write(f"**Sample size:** {n}")

                st.write("**Coefficients:**")
                st.write(f"Intercept: {reg.intercept_:.6f}")
                for i, (coef, var_name) in enumerate(zip(reg.coef_, x_columns)):
                    st.write(f"{var_name}: {coef:.6f}")

                # Model equation
                equation_parts = [f"{reg.intercept_:.4f}"]
                for coef, var_name in zip(reg.coef_, x_columns):
                    if coef >= 0:
                        equation_parts.append(f"+ {coef:.4f}*{var_name}")
                    else:
                        equation_parts.append(f"- {abs(coef):.4f}*{var_name}")

                equation = " ".join(equation_parts)
                st.write(f"**Model Equation:** {y_column} = {equation}")

                # Plots
                fig = make_subplots(rows=1, cols=2, subplot_titles=("Actual vs Predicted", "Residuals vs Fitted"))

                # Actual vs Predicted
                fig.add_trace(go.Scatter(x=y, y=y_pred, mode='markers', name='Data'), row=1, col=1)
                min_val, max_val = min(y.min(), y_pred.min()), max(y.max(), y_pred.max())
                fig.add_trace(go.Scatter(x=[min_val, max_val], y=[min_val, max_val],
                                         mode='lines', name='Perfect Fit'), row=1, col=1)

                # Residuals vs Fitted
                residuals = y - y_pred
                fig.add_trace(go.Scatter(x=y_pred, y=residuals, mode='markers', name='Residuals'), row=1, col=2)
                fig.add_hline(y=0, row=1, col=2, line_dash="dash", line_color="red")

                fig.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig, use_container_width=True)

        else:
            st.error("Need at least 3 numeric columns for multiple regression")


def correlation_covariance():
    st.subheader("Correlation & Covariance Analysis")

    analysis_type = st.selectbox("Analysis Type", [
        "Pearson Correlation",
        "Spearman Correlation",
        "Kendall's Tau",
        "Covariance Matrix",
        "Correlation Matrix"
    ])

    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("**Data Preview:**")
        st.dataframe(df.head())

        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

        if len(numeric_columns) >= 2:
            if analysis_type in ["Pearson Correlation", "Spearman Correlation", "Kendall's Tau"]:
                col1, col2 = st.columns(2)
                with col1:
                    var1 = st.selectbox("Variable 1", numeric_columns)
                with col2:
                    var2 = st.selectbox("Variable 2", [col for col in numeric_columns if col != var1])

                if st.button("Calculate Correlation"):
                    x = df[var1].dropna()
                    y = df[var2].dropna()

                    # Align the data (remove rows where either is NaN)
                    df_clean = df[[var1, var2]].dropna()
                    x = df_clean[var1]
                    y = df_clean[var2]

                    if len(x) < 3:
                        st.error("Need at least 3 valid data points")
                        return

                    if analysis_type == "Pearson Correlation":
                        corr_coef, p_value = stats.pearsonr(x, y)
                        method_name = "Pearson"
                    elif analysis_type == "Spearman Correlation":
                        corr_coef, p_value = stats.spearmanr(x, y)
                        method_name = "Spearman"
                    else:  # Kendall's Tau
                        corr_coef, p_value = stats.kendalltau(x, y)
                        method_name = "Kendall's Tau"

                    st.write(f"**{method_name} Correlation Results:**")
                    st.write(f"Correlation coefficient: {corr_coef:.6f}")
                    st.write(f"p-value: {p_value:.6e}")
                    st.write(f"Sample size: {len(x)}")

                    # Interpretation
                    if abs(corr_coef) >= 0.9:
                        strength = "Very strong"
                    elif abs(corr_coef) >= 0.7:
                        strength = "Strong"
                    elif abs(corr_coef) >= 0.5:
                        strength = "Moderate"
                    elif abs(corr_coef) >= 0.3:
                        strength = "Weak"
                    else:
                        strength = "Very weak"

                    direction = "positive" if corr_coef > 0 else "negative"
                    st.write(f"**Interpretation:** {strength} {direction} correlation")

                    # Significance test
                    if p_value < 0.05:
                        st.success("Correlation is statistically significant (p < 0.05)")
                    else:
                        st.info("Correlation is not statistically significant (p ≥ 0.05)")

                    # Scatter plot
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data'))

                    # Add trend line for Pearson correlation
                    if analysis_type == "Pearson Correlation":
                        z = np.polyfit(x, y, 1)
                        p = np.poly1d(z)
                        fig.add_trace(go.Scatter(x=x, y=p(x), mode='lines', name='Trend Line'))

                    fig.update_layout(
                        title=f"{method_name} Correlation: r = {corr_coef:.4f}",
                        xaxis_title=var1,
                        yaxis_title=var2
                    )

                    st.plotly_chart(fig, use_container_width=True)

            else:  # Covariance or Correlation Matrix
                selected_columns = st.multiselect("Select variables", numeric_columns, default=numeric_columns[:5])

                if len(selected_columns) >= 2 and st.button("Calculate Matrix"):
                    df_selected = df[selected_columns].dropna()

                    if analysis_type == "Covariance Matrix":
                        matrix = df_selected.cov()
                        title = "Covariance Matrix"
                    else:  # Correlation Matrix
                        matrix = df_selected.corr()
                        title = "Correlation Matrix"

                    st.write(f"**{title}:**")
                    st.dataframe(matrix)

                    # Heatmap
                    fig = px.imshow(matrix,
                                    x=matrix.columns,
                                    y=matrix.columns,
                                    color_continuous_scale='RdBu',
                                    aspect='auto',
                                    title=title)
                    fig.update_layout(width=600, height=500)
                    st.plotly_chart(fig, use_container_width=True)

        else:
            st.error("Need at least 2 numeric columns")


def anova_analysis():
    st.subheader("ANOVA Analysis")

    anova_type = st.selectbox("ANOVA Type", [
        "One-Way ANOVA",
        "Two-Way ANOVA"
    ])

    if anova_type == "One-Way ANOVA":
        one_way_anova()
    else:
        two_way_anova()


def one_way_anova():
    st.write("**One-Way ANOVA**")
    st.write("Compare means across multiple groups")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        num_groups = st.number_input("Number of groups", value=3, min_value=2, max_value=10)

        groups_data = []
        group_names = []

        for i in range(num_groups):
            col1, col2 = st.columns(2)
            with col1:
                group_name = st.text_input(f"Group {i + 1} name", value=f"Group {i + 1}")
                group_names.append(group_name)
            with col2:
                group_data = st.text_area(f"Group {i + 1} data (comma-separated)",
                                          value=f"{10 + i * 5}, {12 + i * 5}, {14 + i * 5}, {16 + i * 5}, {18 + i * 5}")
                try:
                    data = [float(x.strip()) for x in group_data.split(",")]
                    groups_data.append(data)
                except:
                    groups_data.append([])

        if st.button("Perform One-Way ANOVA"):
            # Filter out empty groups
            valid_groups = [(name, data) for name, data in zip(group_names, groups_data) if len(data) > 0]

            if len(valid_groups) < 2:
                st.error("Need at least 2 groups with data")
                return

            # Perform ANOVA
            group_names, groups_data = zip(*valid_groups)
            f_stat, p_value = stats.f_oneway(*groups_data)

            # Calculate group statistics
            group_stats = []
            for name, data in valid_groups:
                group_stats.append({
                    'Group': name,
                    'N': len(data),
                    'Mean': np.mean(data),
                    'Std': np.std(data, ddof=1),
                    'Min': np.min(data),
                    'Max': np.max(data)
                })

            # Display results
            st.write("**Group Statistics:**")
            stats_df = pd.DataFrame(group_stats)
            st.dataframe(stats_df)

            st.write("**ANOVA Results:**")
            st.write(f"F-statistic: {f_stat:.6f}")
            st.write(f"p-value: {p_value:.6e}")

            # Degrees of freedom
            k = len(valid_groups)  # number of groups
            N = sum(len(data) for _, data in valid_groups)  # total sample size
            df_between = k - 1
            df_within = N - k

            st.write(f"Degrees of freedom (between): {df_between}")
            st.write(f"Degrees of freedom (within): {df_within}")

            # Decision
            alpha = 0.05
            if p_value < alpha:
                st.success(f"Reject H₀ at α = {alpha} level")
                st.success("There is a significant difference between group means")
            else:
                st.info(f"Fail to reject H₀ at α = {alpha} level")
                st.info("No significant difference between group means")

            # Box plot
            fig = go.Figure()
            for name, data in valid_groups:
                fig.add_trace(go.Box(y=data, name=name))

            fig.update_layout(
                title="Box Plot of Groups",
                yaxis_title="Value"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:  # Upload CSV
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("**Data Preview:**")
            st.dataframe(df.head())

            numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
            categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()

            if len(numeric_columns) >= 1 and len(categorical_columns) >= 1:
                col1, col2 = st.columns(2)
                with col1:
                    dependent_var = st.selectbox("Dependent variable (numeric)", numeric_columns)
                with col2:
                    grouping_var = st.selectbox("Grouping variable (categorical)", categorical_columns)

                if st.button("Perform One-Way ANOVA"):
                    # Clean data
                    df_clean = df[[dependent_var, grouping_var]].dropna()

                    # Get groups
                    groups = []
                    group_names = []
                    for group_name in df_clean[grouping_var].unique():
                        group_data = df_clean[df_clean[grouping_var] == group_name][dependent_var].values
                        groups.append(group_data)
                        group_names.append(str(group_name))

                    if len(groups) < 2:
                        st.error("Need at least 2 groups")
                        return

                    # Perform ANOVA
                    f_stat, p_value = stats.f_oneway(*groups)

                    # Display results similar to manual entry
                    group_stats = []
                    for name, data in zip(group_names, groups):
                        group_stats.append({
                            'Group': name,
                            'N': len(data),
                            'Mean': np.mean(data),
                            'Std': np.std(data, ddof=1),
                            'Min': np.min(data),
                            'Max': np.max(data)
                        })

                    st.write("**Group Statistics:**")
                    stats_df = pd.DataFrame(group_stats)
                    st.dataframe(stats_df)

                    st.write("**ANOVA Results:**")
                    st.write(f"F-statistic: {f_stat:.6f}")
                    st.write(f"p-value: {p_value:.6e}")

                    # Decision
                    alpha = 0.05
                    if p_value < alpha:
                        st.success("Significant difference between groups (p < 0.05)")
                    else:
                        st.info("No significant difference between groups (p ≥ 0.05)")

                    # Box plot
                    fig = px.box(df_clean, x=grouping_var, y=dependent_var,
                                 title="Box Plot by Group")
                    st.plotly_chart(fig, use_container_width=True)

            else:
                st.error("Need at least 1 numeric and 1 categorical column")


def two_way_anova():
    st.write("**Two-Way ANOVA**")
    st.write("Upload a CSV file with numeric dependent variable and two categorical factors")

    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("**Data Preview:**")
        st.dataframe(df.head())

        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()

        if len(numeric_columns) >= 1 and len(categorical_columns) >= 2:
            col1, col2, col3 = st.columns(3)
            with col1:
                dependent_var = st.selectbox("Dependent variable", numeric_columns)
            with col2:
                factor1 = st.selectbox("Factor 1", categorical_columns)
            with col3:
                factor2 = st.selectbox("Factor 2", [col for col in categorical_columns if col != factor1])

            if st.button("Perform Two-Way ANOVA"):
                try:
                    from statsmodels.formula.api import ols
                    from statsmodels.stats.anova import anova_lm

                    # Clean data
                    df_clean = df[[dependent_var, factor1, factor2]].dropna()

                    # Fit the model
                    formula = f'{dependent_var} ~ C({factor1}) + C({factor2}) + C({factor1}):C({factor2})'
                    model = ols(formula, data=df_clean).fit()

                    # Perform ANOVA
                    anova_results = anova_lm(model, typ=2)

                    st.write("**Two-Way ANOVA Results:**")
                    st.dataframe(anova_results)

                    # Interpretation
                    st.write("**Interpretation:**")
                    alpha = 0.05

                    for factor in [f'C({factor1})', f'C({factor2})', f'C({factor1}):C({factor2})']:
                        if factor in anova_results.index:
                            p_val = anova_results.loc[factor, 'PR(>F)']
                            if factor == f'C({factor1})':
                                effect_name = f"Main effect of {factor1}"
                            elif factor == f'C({factor2})':
                                effect_name = f"Main effect of {factor2}"
                            else:
                                effect_name = f"Interaction effect ({factor1} × {factor2})"

                            if p_val < alpha:
                                st.success(f"{effect_name}: Significant (p = {p_val:.6f})")
                            else:
                                st.info(f"{effect_name}: Not significant (p = {p_val:.6f})")

                    # Interaction plot
                    fig = px.box(df_clean, x=factor1, y=dependent_var, color=factor2,
                                 title=f"Box Plot: {dependent_var} by {factor1} and {factor2}")
                    st.plotly_chart(fig, use_container_width=True)

                except ImportError:
                    st.error("statsmodels package required for Two-Way ANOVA. Using simplified approach...")

                    # Simplified approach without statsmodels
                    df_clean = df[[dependent_var, factor1, factor2]].dropna()

                    # Group statistics
                    grouped = df_clean.groupby([factor1, factor2])[dependent_var].agg(['count', 'mean', 'std'])
                    st.write("**Group Statistics:**")
                    st.dataframe(grouped)

                    # Box plot
                    fig = px.box(df_clean, x=factor1, y=dependent_var, color=factor2,
                                 title=f"Box Plot: {dependent_var} by {factor1} and {factor2}")
                    st.plotly_chart(fig, use_container_width=True)

        else:
            st.error("Need at least 1 numeric variable and 2 categorical variables")


def chi_square_tests():
    st.subheader("Chi-Square Tests")

    test_type = st.selectbox("Test Type", [
        "Chi-Square Goodness of Fit",
        "Chi-Square Test of Independence"
    ])

    if test_type == "Chi-Square Goodness of Fit":
        chi_square_goodness_of_fit()
    else:
        chi_square_independence()


def chi_square_goodness_of_fit():
    st.write("**Chi-Square Goodness of Fit Test**")

    st.write("Test whether observed frequencies match expected frequencies")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        num_categories = st.number_input("Number of categories", value=4, min_value=2, max_value=20)

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Observed Frequencies**")
            observed = []
            for i in range(num_categories):
                obs = st.number_input(f"Category {i + 1}", value=10, min_value=0, key=f"obs_{i}")
                observed.append(obs)

        with col2:
            st.write("**Expected Frequencies**")
            expected = []
            for i in range(num_categories):
                exp = st.number_input(f"Category {i + 1}", value=12.5, min_value=0.1, key=f"exp_{i}")
                expected.append(exp)

        if st.button("Perform Chi-Square Test"):
            observed = np.array(observed)
            expected = np.array(expected)

            # Check assumptions
            if np.any(expected < 5):
                st.warning("Warning: Some expected frequencies are less than 5. Results may not be reliable.")

            # Perform test
            chi2_stat, p_value = stats.chisquare(observed, expected)

            # Degrees of freedom
            df = len(observed) - 1

            # Critical value
            alpha = 0.05
            critical_value = stats.chi2.ppf(1 - alpha, df)

            st.write("**Test Results:**")
            st.write(f"Chi-square statistic: {chi2_stat:.6f}")
            st.write(f"p-value: {p_value:.6f}")
            st.write(f"Degrees of freedom: {df}")
            st.write(f"Critical value (α=0.05): {critical_value:.6f}")

            # Decision
            if p_value < alpha:
                st.success("Reject H₀: Observed frequencies differ significantly from expected")
            else:
                st.info("Fail to reject H₀: Observed frequencies do not differ significantly from expected")

            # Create comparison chart
            categories = [f"Category {i + 1}" for i in range(len(observed))]

            fig = go.Figure()
            fig.add_trace(go.Bar(x=categories, y=observed, name='Observed', opacity=0.7))
            fig.add_trace(go.Bar(x=categories, y=expected, name='Expected', opacity=0.7))

            fig.update_layout(
                title="Observed vs Expected Frequencies",
                xaxis_title="Categories",
                yaxis_title="Frequency",
                barmode='group'
            )

            st.plotly_chart(fig, use_container_width=True)


def chi_square_independence():
    st.write("**Chi-Square Test of Independence**")
    st.write("Test whether two categorical variables are independent")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        st.write("**Enter Contingency Table**")

        rows = st.number_input("Number of rows", value=2, min_value=2, max_value=10)
        cols = st.number_input("Number of columns", value=2, min_value=2, max_value=10)

        # Create input grid
        contingency_table = []
        for i in range(rows):
            row = []
            cols_input = st.columns(cols)
            for j in range(cols):
                with cols_input[j]:
                    val = st.number_input(f"R{i + 1}C{j + 1}", value=10, min_value=0, key=f"cell_{i}_{j}")
                    row.append(val)
            contingency_table.append(row)

        if st.button("Perform Independence Test"):
            contingency_table = np.array(contingency_table)

            # Perform test
            chi2_stat, p_value, df, expected = stats.chi2_contingency(contingency_table)

            # Check assumptions
            if np.any(expected < 5):
                st.warning("Warning: Some expected frequencies are less than 5. Results may not be reliable.")

            st.write("**Test Results:**")
            st.write(f"Chi-square statistic: {chi2_stat:.6f}")
            st.write(f"p-value: {p_value:.6f}")
            st.write(f"Degrees of freedom: {df}")

            # Critical value
            alpha = 0.05
            critical_value = stats.chi2.ppf(1 - alpha, df)
            st.write(f"Critical value (α=0.05): {critical_value:.6f}")

            # Decision
            if p_value < alpha:
                st.success("Reject H₀: Variables are not independent (association exists)")
            else:
                st.info("Fail to reject H₀: Variables appear to be independent")

            # Display expected frequencies
            st.write("**Expected Frequencies:**")
            expected_df = pd.DataFrame(expected,
                                       index=[f"Row {i + 1}" for i in range(rows)],
                                       columns=[f"Col {j + 1}" for j in range(cols)])
            st.dataframe(expected_df)

            # Heatmap of observed vs expected
            fig = make_subplots(rows=1, cols=2, subplot_titles=("Observed", "Expected"))

            fig.add_trace(
                go.Heatmap(z=contingency_table, showscale=False, name="Observed"),
                row=1, col=1
            )

            fig.add_trace(
                go.Heatmap(z=expected, showscale=False, name="Expected"),
                row=1, col=2
            )

            fig.update_layout(title="Observed vs Expected Frequencies")
            st.plotly_chart(fig, use_container_width=True)

    else:  # Upload CSV
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("**Data Preview:**")
            st.dataframe(df.head())

            categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()

            if len(categorical_columns) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    var1 = st.selectbox("Variable 1", categorical_columns)
                with col2:
                    var2 = st.selectbox("Variable 2", [col for col in categorical_columns if col != var1])

                if st.button("Perform Independence Test"):
                    # Create contingency table
                    contingency_table = pd.crosstab(df[var1], df[var2])

                    st.write("**Contingency Table:**")
                    st.dataframe(contingency_table)

                    # Perform test
                    chi2_stat, p_value, df_freedom, expected = stats.chi2_contingency(contingency_table)

                    st.write("**Test Results:**")
                    st.write(f"Chi-square statistic: {chi2_stat:.6f}")
                    st.write(f"p-value: {p_value:.6f}")
                    st.write(f"Degrees of freedom: {df_freedom}")

                    # Decision
                    alpha = 0.05
                    if p_value < alpha:
                        st.success("Variables are significantly associated (p < 0.05)")
                    else:
                        st.info("No significant association between variables (p ≥ 0.05)")

                    # Heatmap
                    fig = px.imshow(contingency_table.values,
                                    x=contingency_table.columns,
                                    y=contingency_table.index,
                                    color_continuous_scale='Blues',
                                    aspect='auto',
                                    title=f"Contingency Table: {var1} vs {var2}")
                    st.plotly_chart(fig, use_container_width=True)

            else:
                st.error("Need at least 2 categorical columns")


def confidence_intervals():
    st.subheader("Confidence Intervals")

    interval_type = st.selectbox("Interval Type", [
        "Mean (σ known)",
        "Mean (σ unknown)",
        "Proportion",
        "Difference of Means"
    ])

    if interval_type == "Mean (σ known)":
        mean_known_sigma()
    elif interval_type == "Mean (σ unknown)":
        mean_unknown_sigma()
    elif interval_type == "Proportion":
        proportion_interval()
    else:
        difference_means_interval()


def mean_known_sigma():
    st.write("**Confidence Interval for Mean (σ known)**")

    col1, col2 = st.columns(2)

    with col1:
        sample_mean = st.number_input("Sample mean (x̄)", value=50.0)
        population_sigma = st.number_input("Population std dev (σ)", value=5.0, min_value=0.1)
        sample_size = st.number_input("Sample size (n)", value=30, min_value=1)

    with col2:
        confidence_level = st.selectbox("Confidence level", [90, 95, 99])
        alpha = (100 - confidence_level) / 100

    if st.button("Calculate Confidence Interval"):
        # Z critical value
        z_critical = stats.norm.ppf(1 - alpha / 2)

        # Standard error
        se = population_sigma / math.sqrt(sample_size)

        # Margin of error
        margin_error = z_critical * se

        # Confidence interval
        lower_bound = sample_mean - margin_error
        upper_bound = sample_mean + margin_error

        st.write("**Results:**")
        st.write(f"Sample mean: {sample_mean}")
        st.write(f"Standard error: {se:.6f}")
        st.write(f"Z critical value: {z_critical:.6f}")
        st.write(f"Margin of error: {margin_error:.6f}")

        st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.4f}, {upper_bound:.4f})")

        st.write(
            f"**Interpretation:** We are {confidence_level}% confident that the true population mean lies between {lower_bound:.4f} and {upper_bound:.4f}")


def mean_unknown_sigma():
    st.write("**Confidence Interval for Mean (σ unknown)**")

    input_method = st.radio("Input Method", ["Sample Statistics", "Raw Data"])

    if input_method == "Sample Statistics":
        col1, col2 = st.columns(2)

        with col1:
            sample_mean = st.number_input("Sample mean (x̄)", value=50.0)
            sample_std = st.number_input("Sample std dev (s)", value=5.0, min_value=0.1)
            sample_size = st.number_input("Sample size (n)", value=25, min_value=2)

        with col2:
            confidence_level = st.selectbox("Confidence level", [90, 95, 99])
            alpha = (100 - confidence_level) / 100

        if st.button("Calculate Confidence Interval"):
            # t critical value
            df = sample_size - 1
            t_critical = stats.t.ppf(1 - alpha / 2, df)

            # Standard error
            se = sample_std / math.sqrt(sample_size)

            # Margin of error
            margin_error = t_critical * se

            # Confidence interval
            lower_bound = sample_mean - margin_error
            upper_bound = sample_mean + margin_error

            st.write("**Results:**")
            st.write(f"Sample mean: {sample_mean}")
            st.write(f"Sample std dev: {sample_std}")
            st.write(f"Standard error: {se:.6f}")
            st.write(f"Degrees of freedom: {df}")
            st.write(f"t critical value: {t_critical:.6f}")
            st.write(f"Margin of error: {margin_error:.6f}")

            st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.4f}, {upper_bound:.4f})")

    else:  # Raw Data
        data_input = st.text_area("Enter data (comma-separated)",
                                  value="48, 52, 50, 49, 51, 53, 47, 50, 52, 48")
        confidence_level = st.selectbox("Confidence level", [90, 95, 99])

        if st.button("Calculate Confidence Interval"):
            try:
                data = np.array([float(x.strip()) for x in data_input.split(",")])

                n = len(data)
                sample_mean = np.mean(data)
                sample_std = np.std(data, ddof=1)

                # t critical value
                alpha = (100 - confidence_level) / 100
                df = n - 1
                t_critical = stats.t.ppf(1 - alpha / 2, df)

                # Standard error
                se = sample_std / math.sqrt(n)

                # Margin of error
                margin_error = t_critical * se

                # Confidence interval
                lower_bound = sample_mean - margin_error
                upper_bound = sample_mean + margin_error

                st.write("**Sample Statistics:**")
                st.write(f"Sample size: {n}")
                st.write(f"Sample mean: {sample_mean:.4f}")
                st.write(f"Sample std dev: {sample_std:.4f}")
                st.write(f"Standard error: {se:.6f}")
                st.write(f"t critical value: {t_critical:.6f}")
                st.write(f"Margin of error: {margin_error:.6f}")

                st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.4f}, {upper_bound:.4f})")

            except ValueError:
                st.error("Please enter valid numeric values")


def proportion_interval():
    st.write("**Confidence Interval for Proportion**")

    col1, col2 = st.columns(2)

    with col1:
        x = st.number_input("Number of successes", value=45, min_value=0)
        n = st.number_input("Sample size", value=100, min_value=1)

    with col2:
        confidence_level = st.selectbox("Confidence level", [90, 95, 99])
        method = st.selectbox("Method", ["Wald", "Wilson"])

    if x > n:
        st.error("Number of successes cannot exceed sample size")
        return

    if st.button("Calculate Confidence Interval"):
        p_hat = x / n
        alpha = (100 - confidence_level) / 100
        z_critical = stats.norm.ppf(1 - alpha / 2)

        if method == "Wald":
            # Check normal approximation
            if n * p_hat >= 5 and n * (1 - p_hat) >= 5:
                se = math.sqrt(p_hat * (1 - p_hat) / n)
                margin_error = z_critical * se
                lower_bound = p_hat - margin_error
                upper_bound = p_hat + margin_error

                # Ensure bounds are within [0, 1]
                lower_bound = max(0, lower_bound)
                upper_bound = min(1, upper_bound)

                st.write("**Results (Wald Method):**")
                st.write(f"Sample proportion: {p_hat:.6f}")
                st.write(f"Standard error: {se:.6f}")
                st.write(f"Margin of error: {margin_error:.6f}")

                st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.6f}, {upper_bound:.6f})")
            else:
                st.error("Normal approximation conditions not met for Wald method")

        else:  # Wilson method
            # Wilson score interval
            z2 = z_critical ** 2
            denominator = 1 + z2 / n
            center = (p_hat + z2 / (2 * n)) / denominator
            half_width = z_critical * math.sqrt((p_hat * (1 - p_hat) + z2 / (4 * n)) / n) / denominator

            lower_bound = center - half_width
            upper_bound = center + half_width

            st.write("**Results (Wilson Method):**")
            st.write(f"Sample proportion: {p_hat:.6f}")
            st.write(f"Adjusted center: {center:.6f}")
            st.write(f"Half-width: {half_width:.6f}")

            st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.6f}, {upper_bound:.6f})")


def difference_means_interval():
    st.write("**Confidence Interval for Difference of Means**")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Sample 1**")
        mean1 = st.number_input("Mean 1", value=50.0)
        std1 = st.number_input("Std dev 1", value=5.0, min_value=0.1)
        n1 = st.number_input("Sample size 1", value=30, min_value=1)

    with col2:
        st.write("**Sample 2**")
        mean2 = st.number_input("Mean 2", value=48.0)
        std2 = st.number_input("Std dev 2", value=6.0, min_value=0.1)
        n2 = st.number_input("Sample size 2", value=35, min_value=1)

    confidence_level = st.selectbox("Confidence level", [90, 95, 99])
    equal_var = st.checkbox("Assume equal variances", value=False)

    if st.button("Calculate Confidence Interval"):
        alpha = (100 - confidence_level) / 100
        diff_means = mean1 - mean2

        if equal_var:
            # Pooled standard error
            pooled_var = ((n1 - 1) * std1 ** 2 + (n2 - 1) * std2 ** 2) / (n1 + n2 - 2)
            se = math.sqrt(pooled_var * (1 / n1 + 1 / n2))
            df = n1 + n2 - 2
        else:
            # Welch's t-test
            se = math.sqrt(std1 ** 2 / n1 + std2 ** 2 / n2)
            df = (std1 ** 2 / n1 + std2 ** 2 / n2) ** 2 / (
                        (std1 ** 2 / n1) ** 2 / (n1 - 1) + (std2 ** 2 / n2) ** 2 / (n2 - 1))

        t_critical = stats.t.ppf(1 - alpha / 2, df)
        margin_error = t_critical * se

        lower_bound = diff_means - margin_error
        upper_bound = diff_means + margin_error

        st.write("**Results:**")
        st.write(f"Difference in means (μ₁ - μ₂): {diff_means:.4f}")
        st.write(f"Standard error: {se:.6f}")
        st.write(f"Degrees of freedom: {df:.2f}")
        st.write(f"t critical value: {t_critical:.6f}")
        st.write(f"Margin of error: {margin_error:.6f}")

        st.success(f"**{confidence_level}% Confidence Interval:** ({lower_bound:.4f}, {upper_bound:.4f})")

        # Interpretation
        if lower_bound > 0:
            st.info("The interval suggests μ₁ > μ₂")
        elif upper_bound < 0:
            st.info("The interval suggests μ₁ < μ₂")
        else:
            st.info("The interval includes 0, suggesting no significant difference")


def data_visualization_tools():
    st.subheader("Data Visualization Tools")

    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.write("**Data Preview:**")
        st.dataframe(df.head())

        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()

        plot_type = st.selectbox("Plot Type", [
            "Histogram", "Box Plot", "Scatter Plot", "Bar Chart",
            "Correlation Heatmap", "Pair Plot", "Distribution Plot"
        ])

        if plot_type == "Histogram":
            if numeric_columns:
                column = st.selectbox("Select Column", numeric_columns)
                bins = st.number_input("Number of bins", value=20, min_value=5, max_value=100)

                if st.button("Create Histogram"):
                    fig = px.histogram(df, x=column, nbins=bins, title=f"Histogram of {column}")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Box Plot":
            if numeric_columns:
                y_column = st.selectbox("Y variable", numeric_columns)
                x_column = st.selectbox("X variable (optional)", [None] + categorical_columns)

                if st.button("Create Box Plot"):
                    if x_column:
                        fig = px.box(df, x=x_column, y=y_column, title=f"Box Plot: {y_column} by {x_column}")
                    else:
                        fig = px.box(df, y=y_column, title=f"Box Plot of {y_column}")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Scatter Plot":
            if len(numeric_columns) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    x_column = st.selectbox("X variable", numeric_columns)
                with col2:
                    y_column = st.selectbox("Y variable", [col for col in numeric_columns if col != x_column])

                color_column = st.selectbox("Color by (optional)", [None] + categorical_columns)

                if st.button("Create Scatter Plot"):
                    if color_column:
                        fig = px.scatter(df, x=x_column, y=y_column, color=color_column,
                                         title=f"Scatter Plot: {y_column} vs {x_column}")
                    else:
                        fig = px.scatter(df, x=x_column, y=y_column,
                                         title=f"Scatter Plot: {y_column} vs {x_column}")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Bar Chart":
            if categorical_columns:
                column = st.selectbox("Select Column", categorical_columns)

                if st.button("Create Bar Chart"):
                    value_counts = df[column].value_counts()
                    fig = px.bar(x=value_counts.index, y=value_counts.values,
                                 title=f"Bar Chart of {column}")
                    fig.update_xaxis(title=column)
                    fig.update_yaxis(title="Count")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Correlation Heatmap":
            if len(numeric_columns) >= 2:
                selected_columns = st.multiselect("Select columns", numeric_columns, default=numeric_columns[:5])

                if len(selected_columns) >= 2 and st.button("Create Heatmap"):
                    corr_matrix = df[selected_columns].corr()
                    fig = px.imshow(corr_matrix, color_continuous_scale='RdBu',
                                    title="Correlation Heatmap")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Pair Plot":
            if len(numeric_columns) >= 2:
                selected_columns = st.multiselect("Select columns", numeric_columns, default=numeric_columns[:4])

                if len(selected_columns) >= 2 and st.button("Create Pair Plot"):
                    # Create a simplified pair plot using subplots
                    n_vars = len(selected_columns)
                    fig = make_subplots(rows=n_vars, cols=n_vars,
                                        subplot_titles=selected_columns)

                    for i, col1 in enumerate(selected_columns):
                        for j, col2 in enumerate(selected_columns):
                            if i == j:
                                # Diagonal: histogram
                                fig.add_trace(
                                    go.Histogram(x=df[col1], showlegend=False, name=col1),
                                    row=i + 1, col=j + 1
                                )
                            else:
                                # Off-diagonal: scatter
                                fig.add_trace(
                                    go.Scatter(x=df[col2], y=df[col1], mode='markers',
                                               showlegend=False, name=f"{col1} vs {col2}"),
                                    row=i + 1, col=j + 1
                                )

                    fig.update_layout(height=600, title="Pair Plot")
                    st.plotly_chart(fig, use_container_width=True)

        elif plot_type == "Distribution Plot":
            if numeric_columns:
                column = st.selectbox("Select Column", numeric_columns)

                if st.button("Create Distribution Plot"):
                    fig = make_subplots(rows=2, cols=1,
                                        subplot_titles=("Histogram with KDE", "Q-Q Plot"))

                    # Histogram
                    fig.add_trace(go.Histogram(x=df[column], nbinsx=30, density=True,
                                               name="Histogram"), row=1, col=1)

                    # Q-Q plot
                    qq_theoretical, qq_sample = stats.probplot(df[column].dropna(), dist="norm")
                    fig.add_trace(go.Scatter(x=qq_theoretical[0], y=qq_sample,
                                             mode='markers', name='Sample'), row=2, col=1)
                    fig.add_trace(go.Scatter(x=qq_theoretical[0], y=qq_theoretical[1],
                                             mode='lines', name='Theoretical'), row=2, col=1)

                    fig.update_layout(height=600, title=f"Distribution Analysis of {column}")
                    st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Please upload a CSV file to create visualizations")
