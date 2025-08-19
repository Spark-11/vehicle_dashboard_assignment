import requests
import pandas as pd
import json
from datetime import datetime, timedelta
import time

class VahanDataScraper:
    def __init__(self):
        self.base_urls = {
            'dashboard': 'https://vahan.parivahan.gov.in/vahan4dashboard/',
            'analytics': 'https://analytics.parivahan.gov.in/'
        }
        
    def create_sample_data(self):
        """
        Create realistic sample data based on actual trends
        """
        years = list(range(2019, 2025))
        quarters = ['Q1', 'Q2', 'Q3', 'Q4']
        
        # Vehicle categories
        categories = {
            '2W': {'weight': 0.75, 'base': 15000000},  
            '3W': {'weight': 0.05, 'base': 500000},
            '4W': {'weight': 0.20, 'base': 3000000}
        }
        
        # Major manufacturers by category
        manufacturers = {
            '2W': ['Hero MotoCorp', 'Honda', 'TVS', 'Bajaj', 'Royal Enfield'],
            '3W': ['Bajaj', 'Mahindra', 'Piaggio', 'Tata Motors', 'Force Motors'],
            '4W': ['Maruti Suzuki', 'Hyundai', 'Tata Motors', 'Mahindra', 'Kia']
        }
        
        data = []
        
        for year in years:
            for quarter in quarters:
                for category, cat_info in categories.items():
                    for manufacturer in manufacturers[category]:
                        # Creating realistic growth patterns
                        growth_factor = 1.0
                        if year >= 2020: 
                            growth_factor *= 0.85 if year == 2020 else 1.15
                        
                        base_registrations = cat_info['base'] // len(manufacturers[category])
                        registrations = int(base_registrations * growth_factor * 
                                          (0.8 + 0.4 * hash(f"{year}{quarter}{manufacturer}") % 100 / 100))
                        
                        data.append({
                            'Year': year,
                            'Quarter': quarter,
                            'Category': category,
                            'Manufacturer': manufacturer,
                            'Registrations': registrations,
                            'Date': f"{year}-{quarters.index(quarter)*3+1:02d}-01"
                        })
        
        return pd.DataFrame(data)
    
    def save_data(self, df, filename):
        """Save data to CSV"""
        df.to_csv(f'data/{filename}', index=False)
        print(f"Data saved to data/{filename}")