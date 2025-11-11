# Dashboard Module
# Interactive visualization and reporting

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_revenue_trend(transactions_df, business_id):
    """Plot revenue trend for a specific business."""
    business_data = transactions_df[transactions_df['business_id'] == business_id].copy()
    business_data['date'] = pd.to_datetime(business_data['date'])
    business_data = business_data.sort_values('date')
    
    plt.figure(figsize=(12, 6))
    plt.plot(business_data['date'], business_data['amount'], marker='o', label=f'Business {business_id}')
    plt.xlabel('Date')
    plt.ylabel('Transaction Amount')
    plt.title(f'Revenue Trend - Business {business_id}')
    plt.legend()
    plt.grid(True, alpha=0.3)
    return plt

def plot_industry_comparison(analysis_df):
    """Plot industry comparison chart."""
    plt.figure(figsize=(12, 6))
    analysis_df.plot(kind='bar')
    plt.title('Industry Performance Comparison')
    plt.xlabel('Industry')
    plt.ylabel('Metrics')
    plt.legend()
    plt.xticks(rotation=45)
    return plt

if __name__ == "__main__":
    print("Dashboard Module loaded")
