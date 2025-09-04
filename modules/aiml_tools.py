import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
import seaborn as sns


def show_aiml_tools():
    st.header("🤖 AI/ML Math Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "Linear Regression Tools",
            "Gradient Descent Visualizer",
            "Neural Network Calculators",
            "Confusion Matrix Calculator",
            "Data Normalization Tools",
            "Principal Component Analysis",
            "K-Means Clustering Visualizer",
            "Loss Function Calculator"
        ]
    )

    if tool == "Linear Regression Tools":
        linear_regression_tools()
    elif tool == "Gradient Descent Visualizer":
        gradient_descent_visualizer()
    elif tool == "Neural Network Calculators":
        neural_network_calculators()
    elif tool == "Confusion Matrix Calculator":
        confusion_matrix_calculator()
    elif tool == "Data Normalization Tools":
        data_normalization_tools()
    elif tool == "Principal Component Analysis":
        pca_analysis()
    elif tool == "K-Means Clustering Visualizer":
        kmeans_clustering()
    elif tool == "Loss Function Calculator":
        loss_function_calculator()


def linear_regression_tools():
    st.subheader("Linear Regression Tools")

    input_method = st.radio("Input Method", ["Manual Entry", "Generate Sample Data", "Upload CSV"])

    if input_method == "Manual Entry":
        st.write("**Manual Data Entry**")

        col1, col2 = st.columns(2)
        with col1:
            x_values = st.text_area("X values (comma-separated)", value="1, 2, 3, 4, 5, 6, 7, 8, 9, 10")
        with col2:
            y_values = st.text_area("Y values (comma-separated)",
                                    value="2.1, 3.9, 6.2, 7.8, 10.1, 12.2, 13.8, 16.1, 18.2, 20.1")

        if st.button("Analyze Regression"):
            try:
                x = np.array([float(val.strip()) for val in x_values.split(",")])
                y = np.array([float(val.strip()) for val in y_values.split(",")])

                if len(x) != len(y):
                    st.error("X and Y must have the same number of values")
                    return

                perform_regression_analysis(x, y)

            except ValueError:
                st.error("Please enter valid numeric values")

    elif input_method == "Generate Sample Data":
        st.write("**Generate Sample Data**")

        col1, col2 = st.columns(2)
        with col1:
            n_points = st.number_input("Number of points", value=50, min_value=10, max_value=500)
            slope = st.number_input("True slope", value=2.0)
            intercept = st.number_input("True intercept", value=1.0)

        with col2:
            noise_level = st.slider("Noise level", 0.0, 5.0, 1.0)
            x_range_min = st.number_input("X range min", value=0.0)
            x_range_max = st.number_input("X range max", value=10.0)

        if st.button("Generate and Analyze"):
            np.random.seed(42)  # For reproducibility
            x = np.linspace(x_range_min, x_range_max, n_points)
            y = slope * x + intercept + np.random.normal(0, noise_level, n_points)

            st.write(
                f"**Generated data:** {n_points} points with slope={slope}, intercept={intercept}, noise={noise_level}")

            perform_regression_analysis(x, y)

    elif input_method == "Upload CSV":
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("**Data Preview:**")
            st.dataframe(df.head())

            numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

            if len(numeric_columns) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    x_column = st.selectbox("Select X column", numeric_columns)
                with col2:
                    y_column = st.selectbox("Select Y column", [col for col in numeric_columns if col != x_column])

                if st.button("Analyze Regression"):
                    x = df[x_column].dropna().values
                    y = df[y_column].dropna().values

                    # Align arrays (in case of different NaN patterns)
                    mask = ~(pd.isna(df[x_column]) | pd.isna(df[y_column]))
                    x = df.loc[mask, x_column].values
                    y = df.loc[mask, y_column].values

                    perform_regression_analysis(x, y, x_label=x_column, y_label=y_column)
            else:
                st.error("Need at least 2 numeric columns for regression analysis")


def perform_regression_analysis(x, y, x_label="X", y_label="Y"):
    # Reshape for sklearn
    X = x.reshape(-1, 1)

    # Fit linear regression
    model = LinearRegression()
    model.fit(X, y)

    # Predictions
    y_pred = model.predict(X)

    # Metrics
    r2 = r2_score(y, y_pred)
    mse = mean_squared_error(y, y_pred)
    rmse = np.sqrt(mse)

    # Coefficients
    slope = model.coef_[0]
    intercept = model.intercept_

    st.write("**Regression Results:**")

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Equation:** y = {slope:.4f}x + {intercept:.4f}")
        st.write(f"**R-squared:** {r2:.4f}")
        st.write(f"**Mean Squared Error:** {mse:.4f}")
        st.write(f"**Root Mean Squared Error:** {rmse:.4f}")

    with col2:
        # Correlation coefficient
        correlation = np.corrcoef(x, y)[0, 1]
        st.write(f"**Correlation coefficient:** {correlation:.4f}")
        st.write(f"**Number of points:** {len(x)}")

        # Prediction interval (approximate)
        residuals = y - y_pred
        std_residuals = np.std(residuals)
        st.write(f"**Standard error:** {std_residuals:.4f}")

    # Visualization
    fig = make_subplots(rows=2, cols=2,
                        subplot_titles=("Data and Regression Line", "Residuals vs Fitted",
                                        "Residuals Distribution", "Q-Q Plot"),
                        specs=[[{}, {}], [{}, {}]])

    # Main regression plot
    fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data',
                             marker=dict(color='blue', size=6)), row=1, col=1)
    fig.add_trace(go.Scatter(x=x, y=y_pred, mode='lines', name='Regression Line',
                             line=dict(color='red', width=2)), row=1, col=1)

    # Residuals vs fitted
    fig.add_trace(go.Scatter(x=y_pred, y=residuals, mode='markers', name='Residuals',
                             marker=dict(color='green', size=6)), row=1, col=2)
    fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=2)

    # Residuals histogram
    fig.add_trace(go.Histogram(x=residuals, nbinsx=20, name='Residuals Dist'), row=2, col=1)

    # Q-Q plot for residuals
    from scipy import stats
    (osm, osr), (slope_qq, intercept_qq, r_qq) = stats.probplot(residuals, dist="norm", plot=None)
    fig.add_trace(go.Scatter(x=osm, y=osr, mode='markers', name='Q-Q Plot'), row=2, col=2)
    fig.add_trace(go.Scatter(x=osm, y=slope_qq * osm + intercept_qq, mode='lines',
                             name='Q-Q Line'), row=2, col=2)

    fig.update_xaxes(title_text=x_label, row=1, col=1)
    fig.update_yaxes(title_text=y_label, row=1, col=1)
    fig.update_xaxes(title_text="Fitted Values", row=1, col=2)
    fig.update_yaxes(title_text="Residuals", row=1, col=2)
    fig.update_xaxes(title_text="Residuals", row=2, col=1)
    fig.update_yaxes(title_text="Frequency", row=2, col=1)
    fig.update_xaxes(title_text="Theoretical Quantiles", row=2, col=2)
    fig.update_yaxes(title_text="Sample Quantiles", row=2, col=2)

    fig.update_layout(height=800, showlegend=False, title="Regression Analysis")
    st.plotly_chart(fig, use_container_width=True)

    # Polynomial regression option
    if st.checkbox("Try Polynomial Regression"):
        degree = st.slider("Polynomial degree", 2, 6, 2)

        poly_features = PolynomialFeatures(degree=degree)
        X_poly = poly_features.fit_transform(X)

        poly_model = LinearRegression()
        poly_model.fit(X_poly, y)

        # Generate smooth curve for plotting
        x_smooth = np.linspace(x.min(), x.max(), 100).reshape(-1, 1)
        X_smooth_poly = poly_features.transform(x_smooth)
        y_smooth_pred = poly_model.predict(X_smooth_poly)

        # Metrics for polynomial
        y_poly_pred = poly_model.predict(X_poly)
        r2_poly = r2_score(y, y_poly_pred)
        mse_poly = mean_squared_error(y, y_poly_pred)

        st.write(f"**Polynomial Regression (degree {degree}):**")
        st.write(f"R-squared: {r2_poly:.4f}")
        st.write(f"MSE: {mse_poly:.4f}")

        # Plot comparison
        fig_poly = go.Figure()
        fig_poly.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data'))
        fig_poly.add_trace(go.Scatter(x=x, y=y_pred, mode='lines', name='Linear'))
        fig_poly.add_trace(
            go.Scatter(x=x_smooth.flatten(), y=y_smooth_pred, mode='lines', name=f'Polynomial (deg {degree})'))

        fig_poly.update_layout(title="Linear vs Polynomial Regression",
                               xaxis_title=x_label, yaxis_title=y_label)
        st.plotly_chart(fig_poly, use_container_width=True)


def gradient_descent_visualizer():
    st.subheader("Gradient Descent Visualizer")

    st.write("**Visualize gradient descent optimization for simple functions**")

    function_type = st.selectbox("Function Type", [
        "Quadratic (f(x) = ax² + bx + c)",
        "Cubic (f(x) = ax³ + bx² + cx + d)",
        "Rosenbrock (2D optimization)"
    ])

    if function_type.startswith("Quadratic"):
        col1, col2 = st.columns(2)

        with col1:
            a = st.number_input("Coefficient a", value=1.0, min_value=0.1)
            b = st.number_input("Coefficient b", value=-4.0)
            c = st.number_input("Coefficient c", value=3.0)

        with col2:
            learning_rate = st.slider("Learning Rate", 0.001, 0.5, 0.1)
            max_iterations = st.number_input("Max Iterations", value=50, min_value=10, max_value=200)
            start_x = st.number_input("Starting Point", value=5.0, min_value=-10.0, max_value=10.0)

        if st.button("Run Gradient Descent"):
            # Define function and derivative
            def f(x):
                return a * x ** 2 + b * x + c

            def df_dx(x):
                return 2 * a * x + b

            # Gradient descent
            x_history = [start_x]
            f_history = [f(start_x)]

            x_current = start_x

            for i in range(max_iterations):
                gradient = df_dx(x_current)
                x_new = x_current - learning_rate * gradient

                x_history.append(x_new)
                f_history.append(f(x_new))

                # Stop if converged
                if abs(x_new - x_current) < 1e-6:
                    st.write(f"**Converged after {i + 1} iterations**")
                    break

                x_current = x_new

            # Results
            final_x = x_history[-1]
            final_f = f_history[-1]

            st.write("**Results:**")
            st.write(f"Final x: {final_x:.6f}")
            st.write(f"Final f(x): {final_f:.6f}")
            st.write(f"Theoretical minimum: x = {-b / (2 * a):.6f}, f(x) = {f(-b / (2 * a)):.6f}")

            # Visualization
            x_plot = np.linspace(min(x_history + [-b / (2 * a)]) - 2,
                                 max(x_history + [-b / (2 * a)]) + 2, 300)
            y_plot = f(x_plot)

            fig = go.Figure()

            # Function curve
            fig.add_trace(go.Scatter(x=x_plot, y=y_plot, mode='lines', name='Function',
                                     line=dict(color='blue', width=2)))

            # Gradient descent path
            fig.add_trace(go.Scatter(x=x_history, y=f_history, mode='markers+lines',
                                     name='Gradient Descent Path', marker=dict(size=8, color='red'),
                                     line=dict(color='red', width=2, dash='dash')))

            # Starting point
            fig.add_trace(go.Scatter(x=[start_x], y=[f(start_x)], mode='markers',
                                     name='Start', marker=dict(size=12, color='green')))

            # Final point
            fig.add_trace(go.Scatter(x=[final_x], y=[final_f], mode='markers',
                                     name='Final', marker=dict(size=12, color='orange')))

            # Theoretical minimum
            true_min_x = -b / (2 * a)
            fig.add_trace(go.Scatter(x=[true_min_x], y=[f(true_min_x)], mode='markers',
                                     name='True Minimum', marker=dict(size=12, color='purple')))

            fig.update_layout(title="Gradient Descent Optimization",
                              xaxis_title="x", yaxis_title="f(x)")
            st.plotly_chart(fig, use_container_width=True)

            # Convergence plot
            fig_conv = go.Figure()
            fig_conv.add_trace(go.Scatter(y=f_history, mode='lines+markers', name='Function Value'))
            fig_conv.update_layout(title="Convergence Plot",
                                   xaxis_title="Iteration", yaxis_title="f(x)")
            st.plotly_chart(fig_conv, use_container_width=True)


def neural_network_calculators():
    st.subheader("Neural Network Calculators")

    calculator_type = st.selectbox("Calculator Type", [
        "Activation Functions",
        "Forward Propagation",
        "Backpropagation",
        "Network Parameter Calculator"
    ])

    if calculator_type == "Activation Functions":
        st.write("**Activation Function Visualizer**")

        functions = st.multiselect(
            "Select Activation Functions",
            ["Sigmoid", "Tanh", "ReLU", "Leaky ReLU", "ELU", "Softmax"],
            default=["Sigmoid", "Tanh", "ReLU"]
        )

        x_range = st.slider("X Range", -10.0, 10.0, (-5.0, 5.0))

        if functions:
            x = np.linspace(x_range[0], x_range[1], 1000)

            fig = go.Figure()

            for func_name in functions:
                if func_name == "Sigmoid":
                    y = 1 / (1 + np.exp(-x))
                elif func_name == "Tanh":
                    y = np.tanh(x)
                elif func_name == "ReLU":
                    y = np.maximum(0, x)
                elif func_name == "Leaky ReLU":
                    alpha = 0.01
                    y = np.where(x > 0, x, alpha * x)
                elif func_name == "ELU":
                    alpha = 1.0
                    y = np.where(x > 0, x, alpha * (np.exp(x) - 1))
                elif func_name == "Softmax":
                    # For visualization, show softmax for a single value relative to others
                    exp_x = np.exp(x - np.max(x))  # Numerical stability
                    y = exp_x / (exp_x + 1)  # Simplified 2-class softmax

                fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=func_name))

            fig.update_layout(title="Activation Functions",
                              xaxis_title="Input", yaxis_title="Output")
            st.plotly_chart(fig, use_container_width=True)

            # Show derivatives
            if st.checkbox("Show Derivatives"):
                fig_deriv = go.Figure()

                for func_name in functions:
                    if func_name == "Sigmoid":
                        sigmoid = 1 / (1 + np.exp(-x))
                        y_deriv = sigmoid * (1 - sigmoid)
                    elif func_name == "Tanh":
                        tanh_val = np.tanh(x)
                        y_deriv = 1 - tanh_val ** 2
                    elif func_name == "ReLU":
                        y_deriv = np.where(x > 0, 1, 0)
                    elif func_name == "Leaky ReLU":
                        alpha = 0.01
                        y_deriv = np.where(x > 0, 1, alpha)
                    elif func_name == "ELU":
                        alpha = 1.0
                        y_deriv = np.where(x > 0, 1, alpha * np.exp(x))
                    else:
                        continue  # Skip softmax derivative for simplicity

                    fig_deriv.add_trace(go.Scatter(x=x, y=y_deriv, mode='lines', name=f"{func_name} derivative"))

                fig_deriv.update_layout(title="Activation Function Derivatives",
                                        xaxis_title="Input", yaxis_title="Derivative")
                st.plotly_chart(fig_deriv, use_container_width=True)


def confusion_matrix_calculator():
    st.subheader("Confusion Matrix Calculator")

    input_method = st.radio("Input Method", ["Manual Entry", "Upload Predictions"])

    if input_method == "Manual Entry":
        st.write("**Enter Classification Results**")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Confusion Matrix Values:**")
            tp = st.number_input("True Positives (TP)", value=85, min_value=0)
            fp = st.number_input("False Positives (FP)", value=15, min_value=0)
            tn = st.number_input("True Negatives (TN)", value=90, min_value=0)
            fn = st.number_input("False Negatives (FN)", value=10, min_value=0)

        with col2:
            # Calculate metrics
            total = tp + fp + tn + fn

            if total > 0:
                accuracy = (tp + tn) / total
                precision = tp / (tp + fp) if (tp + fp) > 0 else 0
                recall = tp / (tp + fn) if (tp + fn) > 0 else 0
                specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
                f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

                st.write("**Classification Metrics:**")
                st.write(f"Accuracy: {accuracy:.4f} ({accuracy * 100:.2f}%)")
                st.write(f"Precision: {precision:.4f}")
                st.write(f"Recall (Sensitivity): {recall:.4f}")
                st.write(f"Specificity: {specificity:.4f}")
                st.write(f"F1-Score: {f1:.4f}")

        if st.button("Visualize Confusion Matrix"):
            # Create confusion matrix visualization
            conf_matrix = np.array([[tn, fp], [fn, tp]])
            labels = ['Predicted Negative', 'Predicted Positive']
            true_labels = ['Actual Negative', 'Actual Positive']

            fig = go.Figure(data=go.Heatmap(
                z=conf_matrix,
                x=labels,
                y=true_labels,
                text=conf_matrix,
                texttemplate="%{text}",
                colorscale='Blues'
            ))

            fig.update_layout(title="Confusion Matrix",
                              xaxis_title="Predicted", yaxis_title="Actual")
            st.plotly_chart(fig, use_container_width=True)

            # Additional visualizations
            col1, col2 = st.columns(2)

            with col1:
                # Precision-Recall visualization
                metrics = ['Precision', 'Recall', 'F1-Score', 'Accuracy']
                values = [precision, recall, f1, accuracy]

                fig_metrics = go.Figure(data=[go.Bar(x=metrics, y=values)])
                fig_metrics.update_layout(title="Classification Metrics",
                                          yaxis=dict(range=[0, 1]))
                st.plotly_chart(fig_metrics, use_container_width=True)

            with col2:
                # ROC curve point
                fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
                tpr = tp / (tp + fn) if (tp + fn) > 0 else 0

                fig_roc = go.Figure()
                # Diagonal line (random classifier)
                fig_roc.add_trace(go.Scatter(x=[0, 1], y=[0, 1], mode='lines',
                                             name='Random', line=dict(dash='dash')))
                # Current classifier point
                fig_roc.add_trace(go.Scatter(x=[fpr], y=[tpr], mode='markers',
                                             marker=dict(size=12, color='red'),
                                             name='Current Classifier'))

                fig_roc.update_layout(title="ROC Space",
                                      xaxis_title="False Positive Rate",
                                      yaxis_title="True Positive Rate",
                                      xaxis=dict(range=[0, 1]), yaxis=dict(range=[0, 1]))
                st.plotly_chart(fig_roc, use_container_width=True)


def data_normalization_tools():
    st.subheader("Data Normalization Tools")

    normalization_type = st.selectbox("Normalization Type", [
        "Min-Max Scaling",
        "Z-Score Standardization",
        "Robust Scaling",
        "Unit Vector Scaling"
    ])

    input_method = st.radio("Input Method", ["Manual Entry", "Upload CSV"])

    if input_method == "Manual Entry":
        data_input = st.text_area(
            "Enter Data (comma-separated values)",
            value="10, 25, 30, 45, 50, 65, 70, 85, 90, 100"
        )

        if st.button("Normalize Data"):
            try:
                data = np.array([float(x.strip()) for x in data_input.split(",")])

                if normalization_type == "Min-Max Scaling":
                    min_val = np.min(data)
                    max_val = np.max(data)
                    normalized = (data - min_val) / (max_val - min_val)
                    formula = "(x - min) / (max - min)"

                elif normalization_type == "Z-Score Standardization":
                    mean_val = np.mean(data)
                    std_val = np.std(data, ddof=1)
                    normalized = (data - mean_val) / std_val
                    formula = "(x - μ) / σ"

                elif normalization_type == "Robust Scaling":
                    median_val = np.median(data)
                    iqr = np.percentile(data, 75) - np.percentile(data, 25)
                    normalized = (data - median_val) / iqr
                    formula = "(x - median) / IQR"

                elif normalization_type == "Unit Vector Scaling":
                    norm = np.linalg.norm(data)
                    normalized = data / norm
                    formula = "x / ||x||"

                st.write(f"**{normalization_type}**")
                st.write(f"**Formula:** {formula}")

                # Display results
                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Original Data:**")
                    st.write(f"Mean: {np.mean(data):.4f}")
                    st.write(f"Std: {np.std(data, ddof=1):.4f}")
                    st.write(f"Min: {np.min(data):.4f}")
                    st.write(f"Max: {np.max(data):.4f}")

                with col2:
                    st.write("**Normalized Data:**")
                    st.write(f"Mean: {np.mean(normalized):.4f}")
                    st.write(f"Std: {np.std(normalized, ddof=1):.4f}")
                    st.write(f"Min: {np.min(normalized):.4f}")
                    st.write(f"Max: {np.max(normalized):.4f}")

                # Create comparison visualization
                fig = make_subplots(rows=2, cols=2,
                                    subplot_titles=("Original Data", "Normalized Data",
                                                    "Original Distribution", "Normalized Distribution"))

                # Line plots
                indices = np.arange(len(data))
                fig.add_trace(go.Scatter(x=indices, y=data, mode='lines+markers',
                                         name='Original'), row=1, col=1)
                fig.add_trace(go.Scatter(x=indices, y=normalized, mode='lines+markers',
                                         name='Normalized'), row=1, col=2)

                # Histograms
                fig.add_trace(go.Histogram(x=data, nbinsx=10, name='Original Dist'), row=2, col=1)
                fig.add_trace(go.Histogram(x=normalized, nbinsx=10, name='Normalized Dist'), row=2, col=2)

                fig.update_layout(height=600, showlegend=False,
                                  title=f"{normalization_type} Comparison")
                st.plotly_chart(fig, use_container_width=True)

                # Show data table
                results_df = pd.DataFrame({
                    'Index': indices,
                    'Original': data,
                    'Normalized': normalized
                })

                st.write("**Detailed Results:**")
                st.dataframe(results_df)

            except ValueError:
                st.error("Please enter valid numeric values separated by commas")


def loss_function_calculator():
    st.subheader("Loss Function Calculator")

    loss_type = st.selectbox("Loss Function Type", [
        "Mean Squared Error (MSE)",
        "Mean Absolute Error (MAE)",
        "Cross-Entropy Loss",
        "Hinge Loss",
        "Huber Loss"
    ])

    if loss_type in ["Mean Squared Error (MSE)", "Mean Absolute Error (MAE)", "Huber Loss"]:
        st.write("**Regression Loss Functions**")

        col1, col2 = st.columns(2)

        with col1:
            true_values = st.text_area("True Values (y_true)", value="1.0, 2.0, 3.0, 4.0, 5.0")

        with col2:
            pred_values = st.text_area("Predicted Values (y_pred)", value="1.2, 1.9, 3.1, 4.2, 4.8")

        if loss_type == "Huber Loss":
            delta = st.slider("Delta parameter", 0.1, 2.0, 1.0)

        if st.button("Calculate Loss"):
            try:
                y_true = np.array([float(x.strip()) for x in true_values.split(",")])
                y_pred = np.array([float(x.strip()) for x in pred_values.split(",")])

                if len(y_true) != len(y_pred):
                    st.error("True and predicted values must have the same length")
                    return

                if loss_type == "Mean Squared Error (MSE)":
                    losses = (y_true - y_pred) ** 2
                    total_loss = np.mean(losses)
                    formula = "MSE = (1/n) Σ(y_true - y_pred)²"

                elif loss_type == "Mean Absolute Error (MAE)":
                    losses = np.abs(y_true - y_pred)
                    total_loss = np.mean(losses)
                    formula = "MAE = (1/n) Σ|y_true - y_pred|"

                elif loss_type == "Huber Loss":
                    residual = np.abs(y_true - y_pred)
                    losses = np.where(residual <= delta,
                                      0.5 * (y_true - y_pred) ** 2,
                                      delta * residual - 0.5 * delta ** 2)
                    total_loss = np.mean(losses)
                    formula = f"Huber = 0.5*(y_true-y_pred)² if |residual| ≤ {delta}, else {delta}*|residual| - 0.5*{delta}²"

                st.write(f"**{loss_type}**")
                st.write(f"**Formula:** {formula}")
                st.success(f"**Total Loss:** {total_loss:.6f}")

                # Individual losses
                results_df = pd.DataFrame({
                    'Index': range(len(y_true)),
                    'True': y_true,
                    'Predicted': y_pred,
                    'Error': y_true - y_pred,
                    'Individual Loss': losses
                })

                st.write("**Individual Losses:**")
                st.dataframe(results_df)

                # Visualization
                fig = make_subplots(rows=2, cols=2,
                                    subplot_titles=("True vs Predicted", "Residuals",
                                                    "Individual Losses", "Error Distribution"))

                # True vs Predicted
                fig.add_trace(go.Scatter(x=y_true, y=y_pred, mode='markers', name='Predictions'), row=1, col=1)
                min_val = min(np.min(y_true), np.min(y_pred))
                max_val = max(np.max(y_true), np.max(y_pred))
                fig.add_trace(go.Scatter(x=[min_val, max_val], y=[min_val, max_val],
                                         mode='lines', name='Perfect Prediction'), row=1, col=1)

                # Residuals
                indices = np.arange(len(y_true))
                fig.add_trace(go.Scatter(x=indices, y=y_true - y_pred, mode='markers',
                                         name='Residuals'), row=1, col=2)
                fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=2)

                # Individual losses
                fig.add_trace(go.Bar(x=indices, y=losses, name='Individual Losses'), row=2, col=1)

                # Error distribution
                fig.add_trace(go.Histogram(x=y_true - y_pred, nbinsx=10, name='Error Dist'), row=2, col=2)

                fig.update_layout(height=600, showlegend=False, title=f"{loss_type} Analysis")
                st.plotly_chart(fig, use_container_width=True)

            except ValueError:
                st.error("Please enter valid numeric values")

    elif loss_type == "Cross-Entropy Loss":
        st.write("**Cross-Entropy Loss for Classification**")

        col1, col2 = st.columns(2)

        with col1:
            true_labels = st.text_area("True Labels (0 or 1)", value="1, 0, 1, 1, 0")

        with col2:
            pred_probs = st.text_area("Predicted Probabilities", value="0.9, 0.1, 0.8, 0.7, 0.2")

        if st.button("Calculate Cross-Entropy Loss"):
            try:
                y_true = np.array([int(x.strip()) for x in true_labels.split(",")])
                y_pred = np.array([float(x.strip()) for x in pred_probs.split(",")])

                # Clip predictions to avoid log(0)
                epsilon = 1e-15
                y_pred = np.clip(y_pred, epsilon, 1 - epsilon)

                # Binary cross-entropy
                losses = -(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))
                total_loss = np.mean(losses)

                st.write("**Binary Cross-Entropy Loss**")
                st.write("**Formula:** -[y*log(p) + (1-y)*log(1-p)]")
                st.success(f"**Total Loss:** {total_loss:.6f}")

                # Results table
                results_df = pd.DataFrame({
                    'Index': range(len(y_true)),
                    'True Label': y_true,
                    'Predicted Prob': y_pred,
                    'Individual Loss': losses
                })

                st.dataframe(results_df)

                # Visualization
                fig = make_subplots(rows=1, cols=2,
                                    subplot_titles=("Predicted Probabilities", "Individual Losses"))

                indices = np.arange(len(y_true))
                colors = ['red' if label == 0 else 'blue' for label in y_true]

                fig.add_trace(go.Scatter(x=indices, y=y_pred, mode='markers',
                                         marker=dict(color=colors, size=10),
                                         name='Predictions'), row=1, col=1)
                fig.add_trace(go.Bar(x=indices, y=losses, name='Individual Losses'), row=1, col=2)

                fig.update_layout(title="Cross-Entropy Loss Analysis")
                st.plotly_chart(fig, use_container_width=True)

            except ValueError:
                st.error("Please enter valid values (labels: 0 or 1, probabilities: 0.0 to 1.0)")


# Placeholder functions for other tools
def pca_analysis():
    st.write("**Principal Component Analysis** - Coming soon!")
    st.info("This tool will provide PCA analysis, dimensionality reduction visualization, and eigenvalue calculations.")


def kmeans_clustering():
    st.write("**K-Means Clustering Visualizer** - Coming soon!")
    st.info("This tool will visualize K-means clustering algorithm, show centroids movement, and cluster analysis.")