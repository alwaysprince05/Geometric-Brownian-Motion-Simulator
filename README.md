# 📈 Geometric Brownian Motion (GBM) Simulator

A premium, interactive simulator for **Geometric Brownian Motion (GBM)**, the mathematical foundation for modeling stock prices in the Black-Scholes framework. This tool allows users to visualize stochastic processes with real-time parameter tuning and animated path generation.

---

## 🌟 Features

- **Interactive Dashboard**: Adjust drift ($\mu$), volatility ($\sigma$), and initial price ($S_0$) on the fly.
- **Monte Carlo Simulations**: Generate hundreds of potential price paths simultaneously.
- **Real-time Animation**: Watch the stochastic process evolve over the time horizon.
- **Statistical Analysis**: View the distribution of terminal prices and compare against theoretical expected values.
- **Premium Aesthetics**: Clean, modern UI designed for clarity and visual impact.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/alwaysprince05/UPI_Without_Internet
   cd Geometric-Brownian-Motion-Simulator
   ```

2. **Install dependencies:**
   ```bash
   pip install numpy matplotlib scipy streamlit
   ```

### Usage

To start the interactive web application:
```bash
streamlit run app.py
```

Alternatively, run the standalone animation script:
```bash
python main.py
```

## 🧠 Mathematical Foundation

The simulator uses the stochastic differential equation:
$$dS_t = \mu S_t dt + \sigma S_t dW_t$$

Where:
- $S_t$ is the asset price at time $t$.
- $\mu$ is the drift coefficient (expected return).
- $\sigma$ is the volatility (standard deviation of returns).
- $W_t$ is a Wiener process (Brownian motion).

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Prince Maurya**
- GitHub: [@alwaysprince05](https://github.com/alwaysprince05)
