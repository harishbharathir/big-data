# Business Growth Project

A comprehensive data pipeline and analytics platform for analyzing and forecasting business growth metrics.

## Project Structure

```
business-growth-project/
├── data/
│   ├── transactions.csv      # Transaction-level data
│   └── businesses.csv        # Business metadata
├── spark_etl.py              # PySpark ETL pipeline
├── analysis.py               # Business analysis and metrics
├── forecasting.py            # Time series forecasting
├── dashboard.py              # Visualization and reporting
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## Features

- **ETL Pipeline**: Extract, transform, and load data using Apache Spark
- **Business Analysis**: Statistical analysis of transactions by business and industry
- **Forecasting**: Predict future revenue using machine learning models
- **Visualization**: Interactive dashboards and charts

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Running the ETL Pipeline
```python
from spark_etl import create_spark_session, load_data
spark = create_spark_session()
```

### Running Analysis
```python
from analysis import load_data, calculate_growth_metrics
transactions = load_data('data/transactions.csv')
metrics = calculate_growth_metrics(transactions)
```

### Generating Forecasts
```python
from forecasting import prepare_time_series, forecast_revenue
time_series = prepare_time_series(transactions)
forecast = forecast_revenue(time_series)
```

## Data Files

- **transactions.csv**: Contains transaction records with amounts, dates, and business IDs
- **businesses.csv**: Contains business information including industry and location

## Requirements

- Python 3.8+
- PySpark 3.5.0
- Pandas 2.1.1
- NumPy 1.24.3
- scikit-learn 1.3.1
- Matplotlib 3.8.0
- Seaborn 0.13.0

## License

MIT License
