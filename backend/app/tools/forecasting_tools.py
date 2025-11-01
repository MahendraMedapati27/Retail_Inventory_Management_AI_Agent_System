import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
from typing import List, Dict

async def forecast_demand(sales_data: List[Dict], days_ahead: int = 30) -> Dict:
    """Forecast demand using time series analysis"""
    if not sales_data:
        return {"error": "No sales data available", "forecast_period": f"{days_ahead} days"}
    
    try:
        # Convert to DataFrame
        df = pd.DataFrame(sales_data)
        
        if 'sale_date' not in df.columns or 'quantity' not in df.columns:
            return {"error": "Invalid sales data format", "forecast_period": f"{days_ahead} days"}
        
        df['sale_date'] = pd.to_datetime(df['sale_date'])
        df = df.sort_values('sale_date')
        
        # Aggregate daily sales
        daily_sales = df.groupby('sale_date')['quantity'].sum().reset_index()
        
        if len(daily_sales) < 2:
            return {"error": "Insufficient data for forecasting", "forecast_period": f"{days_ahead} days"}
        
        # Create time features
        daily_sales['days_since_start'] = (daily_sales['sale_date'] - daily_sales['sale_date'].min()).dt.days
        
        # Simple linear regression forecast
        X = daily_sales[['days_since_start']].values
        y = daily_sales['quantity'].values
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict future
        last_day = daily_sales['days_since_start'].max()
        future_days = np.array([[last_day + i] for i in range(1, days_ahead + 1)])
        predictions = model.predict(future_days)
        
        # Calculate confidence intervals (simplified)
        std_error = np.std(y - model.predict(X))
        
        forecast_dates = [daily_sales['sale_date'].max() + timedelta(days=i) for i in range(1, days_ahead + 1)]
        
        forecast_results = {
            "forecast_period": f"{days_ahead} days",
            "predictions": [
                {
                    "date": date.isoformat(),
                    "predicted_demand": max(0, int(pred)),
                    "lower_bound": max(0, int(pred - 1.96 * std_error)),
                    "upper_bound": int(pred + 1.96 * std_error)
                }
                for date, pred in zip(forecast_dates, predictions)
            ],
            "trend": "increasing" if model.coef_[0] > 0 else "decreasing",
            "average_daily_demand": int(daily_sales['quantity'].mean()),
            "model_accuracy": float(model.score(X, y))
        }
        
        return forecast_results
    except Exception as e:
        return {"error": f"Forecasting error: {str(e)}", "forecast_period": f"{days_ahead} days"}

def detect_seasonality(sales_data: List[Dict]) -> Dict:
    """Detect seasonal patterns in sales data"""
    try:
        df = pd.DataFrame(sales_data)
        df['sale_date'] = pd.to_datetime(df['sale_date'])
        
        # Extract month and day of week
        df['month'] = df['sale_date'].dt.month
        df['day_of_week'] = df['sale_date'].dt.dayofweek
        
        if 'quantity' in df.columns:
            monthly_avg = df.groupby('month')['quantity'].mean().to_dict()
            weekly_avg = df.groupby('day_of_week')['quantity'].mean().to_dict()
            
            return {
                "monthly_patterns": monthly_avg,
                "weekly_patterns": weekly_avg,
                "peak_month": max(monthly_avg, key=monthly_avg.get) if monthly_avg else None,
                "peak_day": max(weekly_avg, key=weekly_avg.get) if weekly_avg else None
            }
        else:
            return {"error": "Quantity column not found"}
    except Exception as e:
        return {"error": f"Seasonality detection error: {str(e)}"}

