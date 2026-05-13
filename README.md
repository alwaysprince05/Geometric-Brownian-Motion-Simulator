# ⚡ PRISM-V1: Geometric Brownian Motion Simulator

![Dashboard Preview](dashboard_preview.png)

## 📊 Institutional Quantitative Terminal
PRISM-V1 is a high-fidelity **Geometric Brownian Motion (GBM)** simulator designed with an institutional HFT (High-Frequency Trading) aesthetic. It provides real-time stochastic path generation and risk analytics for financial modeling.

### 🚀 Key Features
- **Stochastic Path Engine**: Simulates multiple price paths using the GBM stochastic differential equation: $dS_t = \mu S_t dt + \sigma S_t dW_t$.
- **HFT Terminal UI**: Sleek, dark-mode interface built with Streamlit and custom CSS for a premium trading feel.
- **Real-time Analytics**: Instant calculation of Terminal Price statistics (Mean, Volatility, Max/Min ranges).
- **Interactive Visualizations**: High-performance Plotly charts showing individual paths, expected value projections, and terminal distributions.
- **Configurable Parameters**: Full control over Annual Drift ($\mu$), Volatility ($\sigma$), Time Horizon, and Stochastic Seeds.

## 🛠 Installation & Usage

### Prerequisites
- Python 3.8+
- Pip

### Setup
1. Clone the repository:
   ```bash
   git clone git@github.com:alwaysprince05/Geometric-Brownian-Motion-Simulator.git
   cd Geometric-Brownian-Motion-Simulator
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Requirements include `streamlit`, `numpy`, `plotly`, and `pandas`)*

4. Launch the terminal:
   ```bash
   streamlit run app.py
   ```

## 🧪 Mathematical Model
The simulator uses the closed-form solution of the GBM SDE:
$$S_t = S_0 \exp\left(\left(\mu - \frac{\sigma^2}{2}\right)t + \sigma W_t\right)$$
Where $W_t \sim N(0, t)$ represents standard Brownian motion.

## 👤 Author
Developed by **alwaysprince05** (Prince Maurya).
- **GitHub**: [@alwaysprince05](https://github.com/alwaysprince05)
- **Email**: prince.p24@medhaviskillsuniversity.edu.in

---
🔒 **PRISM QUANT ENGINE** | SECURE TERMINAL | v2.4.0-STABLE
