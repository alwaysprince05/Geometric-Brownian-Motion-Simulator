import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils.gbm import simulate_gbm_paths
import pandas as pd
import time

# Set page config for a premium institutional feel
st.set_page_config(
    page_title="HFT Terminal | GBM Simulator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Advanced CSS for HFT Institutional Branding
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;700&display=swap');
    
    :root {
        --terminal-bg: #05070a;
        --neon-green: #00ff41;
        --neon-red: #ff3131;
        --border-color: #1a1e23;
        --text-primary: #e0e0e0;
        --glass-bg: rgba(13, 17, 23, 0.7);
    }

    .main {
        background-color: var(--terminal-bg);
    }
    
    .stApp {
        background-image: radial-gradient(circle at 50% 50%, #0d1117 0%, #05070a 100%);
    }

    /* Custom Metric Styling */
    div[data-testid="stMetric"] {
        background: var(--glass-bg);
        border: 1px solid var(--border-color);
        padding: 20px;
        border-radius: 4px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    div[data-testid="stMetric"]:hover {
        border-color: var(--neon-green);
        transform: translateY(-2px);
    }

    div[data-testid="stMetricLabel"] {
        font-family: 'Inter', sans-serif;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #8b949e !important;
        font-size: 0.8rem !important;
    }

    div[data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace;
        color: var(--neon-green) !important;
        font-size: 1.8rem !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0d1117;
        border-right: 1px solid var(--border-color);
    }

    /* Header Styling */
    .terminal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        border-bottom: 2px solid var(--border-color);
        margin-bottom: 25px;
    }

    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        background-color: var(--neon-green);
        border-radius: 50%;
        margin-right: 8px;
        box-shadow: 0 0 8px var(--neon-green);
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.4; }
        100% { opacity: 1; }
    }

    /* Global Typography */
    h1, h2, h3 {
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 700 !important;
    }
    
    .stMarkdown p {
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# Top Header Section
st.markdown("""
    <div class="terminal-header">
        <div>
            <h1 style='margin:0; font-size: 1.5rem;'>⚡ PRISM-V1 : GBM SIMULATOR</h1>
            <p style='margin:0; color:#8b949e; font-size: 0.8rem;'>INSTITUTIONAL QUANTITATIVE ENGINE</p>
        </div>
        <div style='text-align: right;'>
            <span class="status-indicator"></span>
            <span style='font-family: "JetBrains Mono", monospace; color: #00ff41; font-size: 0.9rem;'>SYSTEM ONLINE</span>
            <p style='margin:0; color:#8b949e; font-size: 0.7rem;'>v2.4.0-STABLE | """ + time.strftime("%H:%M:%S UTC") + """</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Sidebar Parameters with refined UI
with st.sidebar:
    st.markdown("### 🛠 CONFIGURATION")
    s0 = st.number_input("INITIAL PRICE ($S_0$)", value=100.0, step=1.0)
    mu = st.slider(r"ANNUAL DRIFT ($\mu$)", min_value=-0.5, max_value=0.5, value=0.07, step=0.01)
    sigma = st.slider(r"VOLATILITY ($\sigma$)", min_value=0.01, max_value=1.0, value=0.20, step=0.01)
    
    st.markdown("---")
    t_horizon = st.number_input("TIME HORIZON (YEARS)", value=1.0, step=0.1)
    n_steps = st.number_input("TIME STEPS / YEAR", value=252, step=10)
    m_paths = st.number_input("EXECUTION PATHS", value=50, step=10)
    seed = st.number_input("STOCHASTIC SEED", value=42, step=1)

    st.divider()
    st.markdown("""
        <div style='background: rgba(0, 255, 65, 0.05); padding: 15px; border-left: 3px solid #00ff41;'>
            <p style='margin:0; font-size: 0.8rem; color: #00ff41;'><b>GBM MODEL</b></p>
            <p style='margin:0; font-size: 0.75rem;'>dSₜ = μSₜdt + σSₜdWₜ</p>
        </div>
    """, unsafe_allow_html=True)

# Run Simulation Engine
with st.spinner("CALCULATING PATHS..."):
    t, paths = simulate_gbm_paths(s0, mu, sigma, t_horizon, n_steps, int(m_paths), int(seed))
    expected_path = s0 * np.exp(mu * t)

# Layout Architecture
col1, col2 = st.columns([3.2, 1])

with col1:
    # Plotly Figure - Institutional Style
    fig = go.Figure()

    # Individual Simulation Paths
    colors = ['rgba(0, 255, 65, 0.12)', 'rgba(0, 150, 255, 0.1)', 'rgba(139, 148, 158, 0.08)']
    for i in range(min(int(m_paths), 150)): 
        fig.add_trace(go.Scatter(
            x=t, y=paths[i],
            mode='lines',
            line=dict(width=0.8, color='rgba(0, 255, 65, 0.15)'),
            hoverinfo='none',
            showlegend=False
        ))

    # Expected Value Projection
    fig.add_trace(go.Scatter(
        x=t, y=expected_path,
        mode='lines',
        line=dict(color='#ff3131', width=2.5, dash='dash'),
        name='EXPECTED VALUE'
    ))

    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(
            title="T (YEARS)",
            gridcolor='#1a1e23',
            zerolinecolor='#1a1e23',
            tickfont=dict(family='JetBrains Mono', color='#8b949e')
        ),
        yaxis=dict(
            title="PRICE ($)",
            gridcolor='#1a1e23',
            zerolinecolor='#1a1e23',
            tickfont=dict(family='JetBrains Mono', color='#8b949e')
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(family='JetBrains Mono', size=10, color='#8b949e')
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=650,
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

with col2:
    st.markdown("### 📊 RISK METRICS")
    terminal_prices = paths[:, -1]
    
    avg_terminal = np.mean(terminal_prices)
    std_terminal = np.std(terminal_prices)
    max_p = np.max(terminal_prices)
    min_p = np.min(terminal_prices)
    sharpe = (mu - 0.02) / sigma if sigma != 0 else 0 # Simple Sharpe proxy

    st.metric("AVG TERMINAL", f"${avg_terminal:.2f}", f"{(avg_terminal/s0 - 1)*100:.1f}%")
    st.metric("VOLATILITY (σ)", f"${std_terminal:.2f}")
    st.metric("MAX RANGE", f"${max_p:.2f}")
    st.metric("MIN RANGE", f"${min_p:.2f}")
    
    # Terminal Price Distribution
    st.markdown("### 🔔 DISTRIBUTION")
    hist_fig = go.Figure(data=[go.Histogram(
        x=terminal_prices, 
        nbinsx=25, 
        marker=dict(
            color='#00ff41',
            line=dict(width=1, color='#00ff41')
        ),
        opacity=0.6
    )])
    hist_fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, tickfont=dict(family='JetBrains Mono', size=8)),
        yaxis=dict(showgrid=False, showticklabels=False),
        margin=dict(l=0, r=0, t=0, b=0),
        height=250,
        showlegend=False
    )
    st.plotly_chart(hist_fig, use_container_width=True, config={'displayModeBar': False})

# Footer
st.markdown("---")
f_col1, f_col2 = st.columns(2)
with f_col1:
    st.markdown("🔒 **PRISM QUANT ENGINE** | SECURE TERMINAL")
with f_col2:
    st.markdown("<div style='text-align: right; color: #8b949e; font-size: 0.8rem;'>DESIGNED BY PRINCE MAURYA | ALWAYS PRINCE</div>", unsafe_allow_html=True)
