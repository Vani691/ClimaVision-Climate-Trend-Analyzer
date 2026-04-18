<div align="center">

# 🌍 ClimaVision: Climate Trend Analyzer

> An end-to-end climate analytics and forecasting system that detects trends, highlights anomalies, and predicts future temperature patterns using statistical analysis, time-series feature engineering, and interactive dashboarding.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-purple?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Project-Completed-success?style=for-the-badge)

</div>

---

## 📌 Project Overview

**ClimaVision** is a complete data science pipeline built to analyze climate patterns over time using both **simulated** and **real-world datasets**. It transforms long-term, noisy, and seasonal raw climate data into actionable insights through a structured pipeline.

Designed as an industry-oriented proof of work, this project demonstrates core competencies relevant to Data Science, Environmental Analytics, and Business Intelligence roles.

### 🎯 The Problem It Solves
Climate data is historically difficult to interpret directly from raw tables. Organizations in environmental consulting, energy, agritech, and public policy need robust systems to:
* Detect long-term temperature shifts.
* Identify unusual climate behavior and extreme events.
* Analyze seasonal variations.
* Forecast future temperature trends.

---

## ✨ Key Features

* **📥 Dual-Data Support:** Seamlessly process both synthetic control data and real-world CSV uploads.
* **🧹 Smart Preprocessing:** Automatic schema detection, datetime conversion, and missing-value handling.
* **🧠 Time-Series Engineering:** Extraction of seasonal patterns, rolling averages, and time-dependent features.
* **⚠️ Hybrid Anomaly Detection:** Combines Residual-based and Z-Score statistical methods for a robust, final anomaly signal.
* **🔮 Predictive Forecasting:** Utilizes Meta's **Prophet** model to predict future trends while accounting for seasonality.
* **🌐 Interactive Dashboard:** A fully responsive Streamlit application featuring Plotly-powered interactive visualizations.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    %% Styling
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:1px,color:#333;
    classDef highlight fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#000;
    classDef final fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000;
    classDef ui fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000;

    A[Raw Climate Dataset<br/>Synthetic or Real CSV]:::highlight --> B[Schema Detection]
    B --> C[Preprocessing Pipeline]
    C --> D[Feature Engineering]

    subgraph Feature Engineering Module
        D --> D1[Year / Month Extraction]
        D --> D2[Rolling Temperature Features]
        D --> D3[Lag / Time-Based Patterns]
    end

    D1 & D2 & D3 --> E[Trend Analysis]
    D1 & D2 & D3 --> F[Anomaly Detection]
    D1 & D2 & D3 --> G[Forecasting]

    subgraph Detection Strategies
        F --> F1[Residual-Based Detection]
        F --> F2[Z-Score Detection]
        F1 --> F3[Final Combined Anomaly Signal]:::highlight
        F2 --> F3
    end

    G --> G1[Prophet Forecast Model]:::highlight

    E --> H[Visual Outputs]
    F3 --> H
    G1 --> H

    H --> I[Saved Graphs]:::final
    H --> J[Streamlit Dashboard]:::ui
    H --> K[Project Insights / Reporting]:::final
```

---

## ⚙️ Tech Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Machine Learning** | Prophet, Scikit-learn |
| **Web Dashboard** | Streamlit |
| **Environment** | VS Code, Jupyter Notebook |

---

## 📂 Project Structure

<details>
<summary>Click to expand folder structure</summary>

```text
ClimaVision-Climate_Trend_Analyzer/
│
├── app/
│   └── app.py                      # Streamlit Dashboard main file
│
├── assets/
│   └── dashboard/                  # UI Screenshots for documentation
│       ├── dashboard_overview.png
│       ├── anomaly_detection.png
│       ├── trend_analysis.png
│       └── prophet_forecast.png
│
├── data/
│   ├── raw/                        # Original, immutable datasets
│   │   └── climate_data.csv
│   └── processed/                  # Cleaned data ready for modeling
│       ├── cleaned_climate_data.csv
│       └── final_climate_data.csv
│
├── notebooks/
│   └── 01_data_exploration.ipynb   # EDA and prototyping
│
├── outputs/
│   ├── graphs/                     # Generated visual outputs
│   │   ├── anomalies_plot.png
│   │   ├── forecast.png
│   │   └── temperature_trend.png
│   └── reports/
│
├── src/                            # Core pipeline modules
│   ├── anomaly_detection.py
│   ├── data_generator.py           # Synthetic data generation
│   ├── feature_engineering.py
│   ├── preprocessing.py
│   ├── prophet_forecasting.py
│   └── visualization.py
│
├── main.py                         # Execute the full backend pipeline
├── README.md
└── requirements.txt
```
</details>

---

## 🧠 Methodology Deep Dive

### 1. Smart Preprocessing
Real-world datasets are messy. The system automatically scans uploaded CSVs to identify target columns (e.g., mapping `dt`, `date`, or `Time` to a standard `Date` column, and handling missing/NaN values gracefully).

### 2. Hybrid Anomaly Detection
To prevent false positives from standard seasonal changes, ClimaVision uses a two-pronged approach:
* **Residual-Based:** `Residual = Temperature - Rolling Average`. Detects localized spikes.
* **Z-Score:** Standardizes data to find global statistical outliers.
* *Result:* The final anomaly signal is triggered only when specific thresholds are met, ensuring high confidence in reported climate events.

### 3. Prophet Forecasting
Traditional regression models fail on cyclical climate data. By implementing Meta's **Prophet**, the system successfully models long-term warming trends while explicitly respecting yearly seasonal cycles.

---

## ▶️ Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository
```bash
git clone https://github.com/Vani691/ClimaVision-Climate-Trend-Analyzer.git
cd ClimaVision-Climate_Trend_Analyzer
```

### 2. Create a Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```
**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Pipeline & Dashboard
Run the backend pipeline to generate data and train the model:
```bash
python main.py
```
Launch the interactive dashboard:
```bash
streamlit run app/app.py
```

---

## 📊 Dashboard Previews



| Main Dashboard | Anomaly Detection |
| :---: | :---: |
| <img src="assets/dashboard/anomaly_detection.png" width="400" alt="Dashboard Overview"> | <img src="assets/dashboard/ExternalData_AnomalyDetection.png" width="400" alt="Anomaly Detection"> |
| **Trend Analysis** | **Prophet Forecast** |
| <img src="assets/dashboard/trend_analysis.png" width="400" alt="Trend Analysis"> | <img src="assets/dashboard/prophet_forecast.png" width="400" alt="Prophet Forecast"> |

---

## 🚀 Future Roadmap

- [ ] **Geospatial Analytics:** Map-based visualizations for region-wise climate comparisons.
- [ ] **Multi-variable Forecasting:** Integrating rainfall, humidity, and CO₂ metrics.
- [ ] **Live Data API Integration:** Fetching real-time meteorological data.
- [ ] **Cloud Deployment:** Hosting the Streamlit app on Streamlit Cloud or Render.

---

## 👩‍💻 Author

**Shravani Mane** 
CSE-AIML Undergraduate | Machine Learning Developer | Building Data Science & ML Systems

⭐ *If you found this project helpful or interesting, please consider starring the repository!*
