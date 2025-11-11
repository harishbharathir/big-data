# Business Analysis Module
# Performs statistical and exploratory analysis on business data

import pandas as pd
import numpy as np

def load_data(file_path):
    """Load data from CSV file."""
    return pd.read_csv(file_path)

def calculate_growth_metrics(transactions_df, businesses_df):
    """Calculate key growth metrics for businesses."""
    merged_df = transactions_df.merge(businesses_df, on='business_id', how='left')
    
    growth_metrics = merged_df.groupby('business_name').agg({
        'amount': ['sum', 'mean', 'count'],
        'date': ['min', 'max']
    }).round(2)
    
    return growth_metrics

def analyze_by_industry(transactions_df, businesses_df):
    """Analyze metrics by industry."""
    merged_df = transactions_df.merge(businesses_df, on='business_id', how='left')
    
    industry_analysis = merged_df.groupby('industry').agg({
        'amount': ['sum', 'mean'],
        'business_id': 'nunique'
    }).round(2)
    
    return industry_analysis

if __name__ == "__main__":
    print("Business Analysis Module loaded")
