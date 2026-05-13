import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils.gbm import simulate_gbm_paths
import pandas as pd

# Set page config for a premium feel
st.set_page_config(
    page_title="GBM Simulator | Quant Terminal",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for glassmorphism and premium look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    h1, h2, h3 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📈 Geometric Brownian Motion Simulator")
st.markdown("### Interactive Quantitative Finance Terminal")

# Sidebar Parameters
with st.sidebar:
    st.header("Simulation Parameters")
    s0 = st.number_input("Initial Price ($S_0$)", value=100.0, step=1.0)
    mu = st.slider("Drift ($\mu$)", min_value=-0.5, max_value=0.5, value=0.07, step=0.01)
    sigma = st.slider("Volatility ($\sigma$)", min_value=0.01, max_value=1.0, value=0.20, step=0.01)
    t_horizon = st.number_input("Time Horizon (Years)", value=1.0, step=0.1)
    n_steps = st.number_input("Time Steps", value=252, step=10)
    m_paths = st.number_input("Number of Paths", value=50, step=10)
    seed = st.number_input("Random Seed", value=42, step=1)

    st.divider()
    st.info("GBM is defined by: $dS_t = \mu S_t dt + \sigma S_t dW_t$")

# Run Simulation
t, paths = simulate_gbm_paths(s0, mu, sigma, t_horizon, n_steps, int(m_paths), int(seed))
expected_path = s0 * np.exp(mu * t)

# Layout: 2 Columns
col1, col2 = st.columns([3, 1])

with col1:
    # Plotly Figure
    fig = go.Figure()

    # Individual Paths
    for i in range(min(int(m_paths), 100)): # Limit to 100 paths for performance
        fig.add_trace(go.Scatter(
            x=t, y=paths[i],
            mode='lines',
            line=dict(width=1, color='rgba(0, 150, 255, 0.2)'),
            showlegend=False
        ))

    # Expected Path
    fig.add_trace(go.Scatter(
        x=t, y=expected_path,
        mode='lines',
        line=dict(color='red', width=3),
        name='Expected Value'
    ))

    fig.update_layout(
        title="Simulated Price Paths",
        xaxis_title="Time (Years)",
        yaxis_title="Price ($)",
        template="plotly_dark",
        margin=dict(l=20, r=20, t=40, b=20),
        height=600,
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.header("Key Metrics")
    terminal_prices = paths[:, -1]
    
    avg_terminal = np.mean(terminal_prices)
    std_terminal = np.std(terminal_prices)
    max_p = np.max(terminal_prices)
    min_p = np.min(terminal_prices)

    st.metric("Avg. Terminal Price", f"${avg_terminal:.2f}", f"{(avg_terminal/s0 - 1)*100:.1f}%")
    st.metric("Standard Deviation", f"${std_terminal:.2f}")
    st.metric("Max Price", f"${max_p:.2f}")
    st.metric("Min Price", f"${min_p:.2f}")

    # Terminal Price Distribution
    st.header("Terminal Dist.")
    hist_fig = go.Figure(data=[go.Histogram(x=terminal_prices, nbinsx=30, marker_color='rgba(0, 150, 255, 0.6)')])
    hist_fig.update_layout(
        template="plotly_dark",
        margin=dict(l=0, r=0, t=0, b=0),
        height=300,
        showlegend=False
    )
    st.plotly_chart(hist_fig, use_container_width=True)

st.divider()
st.markdown("Developed by **Prince Maurya** | [GitHub](https://github.com/alwaysprince05)")
