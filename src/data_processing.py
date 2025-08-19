import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self, data_file):
        self.df = pd.read_csv(data_file)
        self.process_dates()
    
    def process_dates(self):
        """Process date columns"""
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df['Year'] = self.df['Date'].dt.year
        self.df['Month'] = self.df['Date'].dt.month
        
    def calculate_yoy_growth(self):
        """Calculate Year-over-Year growth"""[24]
        self.df = self.df.sort_values(['Category', 'Manufacturer', 'Date'])
        
        # Calculate YoY growth for each category-manufacturer combination
        self.df['YoY_Growth'] = self.df.groupby(['Category', 'Manufacturer'])['Registrations'].pct_change(periods=4) * 100
        
        return self.df
    
    def calculate_qoq_growth(self):
        """Calculate Quarter-over-Quarter growth"""[24]
        self.df['QoQ_Growth'] = self.df.groupby(['Category', 'Manufacturer'])['Registrations'].pct_change(periods=1) * 100
        
        return self.df
    
    def get_category_summary(self, start_date=None, end_date=None):
        """Get category-wise summary"""
        filtered_df = self.filter_by_date(start_date, end_date)
        
        summary = filtered_df.groupby(['Category', 'Year']).agg({
            'Registrations': 'sum',
            'YoY_Growth': 'mean',
            'QoQ_Growth': 'mean'
        }).reset_index()
        
        return summary
    
    def get_manufacturer_summary(self, category=None):
        """Get manufacturer-wise summary"""
        if category:
            filtered_df = self.df[self.df['Category'] == category]
        else:
            filtered_df = self.df
            
        summary = filtered_df.groupby(['Manufacturer', 'Year']).agg({
            'Registrations': 'sum',
            'YoY_Growth': 'mean'
        }).reset_index()
        
        return summary
    
    def filter_by_date(self, start_date, end_date):
        """Filter data by date range"""
        if start_date and end_date:
            mask = (self.df['Date'] >= start_date) & (self.df['Date'] <= end_date)
            return self.df[mask]
        return self.df
    
    def calculate_growth_metrics(self, df):
        """Calculate comprehensive growth metrics - ADD THIS METHOD"""
        
        # YoY Growth calculation
        df_yearly = df.groupby(['Category', 'Manufacturer', 'Year'])['Registrations'].sum().reset_index()
        df_yearly['YoY_Growth'] = df_yearly.groupby(['Category', 'Manufacturer'])['Registrations'].pct_change() * 100
        
        # QoQ Growth calculation  
        df_quarterly = df.groupby(['Category', 'Manufacturer', 'Year', 'Quarter'])['Registrations'].sum().reset_index()
        df_quarterly['QoQ_Growth'] = df_quarterly.groupby(['Category', 'Manufacturer'])['Registrations'].pct_change() * 100
        
        # Market share calculations
        total_by_year = df.groupby(['Year', 'Category'])['Registrations'].sum()
        df_market_share = df.groupby(['Year', 'Category', 'Manufacturer'])['Registrations'].sum().reset_index()
        
        return df_yearly, df_quarterly, df_market_share
    
    def calculate_advanced_metrics(self):
        """Additional advanced calculations - ADD THIS METHOD"""
        # Moving averages
        self.df['MA_3_Quarters'] = self.df.groupby(['Category', 'Manufacturer'])['Registrations'].rolling(3).mean().reset_index(0, drop=True)
        
        # Market penetration
        total_market = self.df.groupby(['Year', 'Quarter'])['Registrations'].transform('sum')
        self.df['Market_Share'] = (self.df['Registrations'] / total_market) * 100
        return self.df