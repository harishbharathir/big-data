# Forecasting Module
# Time series forecasting and predictive analytics

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import numpy as np

def prepare_time_series(transactions_df):
    """Prepare time series data for forecasting."""
    transactions_df['date'] = pd.to_datetime(transactions_df['date'])
    time_series = transactions_df.groupby(['date', 'business_id'])['amount'].sum().reset_index()
    return time_series

def forecast_revenue(time_series_df, periods=30):
    """Forecast future revenue using linear regression."""
    forecasts = {}
    
    for business_id in time_series_df['business_id'].unique():
        business_data = time_series_df[time_series_df['business_id'] == business_id].copy()
        
        if len(business_data) > 1:
            X = np.arange(len(business_data)).reshape(-1, 1)
            y = business_data['amount'].values
            
            model = LinearRegression()
            model.fit(X, y)
            
            future_X = np.arange(len(business_data), len(business_data) + periods).reshape(-1, 1)
            forecast = model.predict(future_X)
            forecasts[business_id] = forecast
    
    return forecasts

if __name__ == "__main__":
    print("Forecasting Module loaded")
