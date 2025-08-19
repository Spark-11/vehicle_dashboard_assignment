import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_processing import DataProcessor

def main():
    st.set_page_config(
        page_title="Vehicle Registration Dashboard",
        page_icon="🚗",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🚗 Vehicle Registration Analytics Dashboard")
    st.markdown("**Investor-Friendly Vehicle Registration Trends & Growth Analysis**")
    
    if 'processor' not in st.session_state:
        st.session_state.processor = DataProcessor('data/vehicle_registrations.csv')
        st.session_state.df = st.session_state.processor.calculate_yoy_growth()
        st.session_state.df = st.session_state.processor.calculate_qoq_growth()
    
    create_sidebar_filters()
    
    filtered_df = apply_filters()
    
    create_main_dashboard(filtered_df)

def create_sidebar_filters():
    """Create sidebar with filters and store values in session state"""
    st.sidebar.header("📊 Dashboard Filters")
    
    st.sidebar.subheader("📅 Date Range")
    col1, col2 = st.sidebar.columns(2)
    
    available_years = sorted(st.session_state.df['Year'].unique())
    
    with col1:
        start_year = st.selectbox("Start Year", 
                                options=available_years,
                                index=0,
                                key="start_year_filter")
    with col2:
        end_year = st.selectbox("End Year",
                              options=available_years,
                              index=len(available_years)-1,
                              key="end_year_filter")
    
    st.sidebar.subheader("🚲 Vehicle Categories")
    categories = st.sidebar.multiselect(
        "Select Categories",
        options=sorted(st.session_state.df['Category'].unique()),
        default=sorted(st.session_state.df['Category'].unique()),
        key="categories_filter"
    )
    
    st.sidebar.subheader("🏭 Manufacturers")
    all_manufacturers = sorted(st.session_state.df['Manufacturer'].unique())
    manufacturers = st.sidebar.multiselect(
        "Select Manufacturers",
        options=all_manufacturers,
        default=all_manufacturers, 
        key="manufacturers_filter"
    )
    
    st.session_state.filter_start_year = start_year
    st.session_state.filter_end_year = end_year
    st.session_state.filter_categories = categories
    st.session_state.filter_manufacturers = manufacturers

def apply_filters():
    """Apply all active filters to the dataframe"""
    filtered_df = st.session_state.df.copy()
    
    if hasattr(st.session_state, 'filter_start_year') and hasattr(st.session_state, 'filter_end_year'):
        filtered_df = filtered_df[
            (filtered_df['Year'] >= st.session_state.filter_start_year) &
            (filtered_df['Year'] <= st.session_state.filter_end_year)
        ]
    
    if hasattr(st.session_state, 'filter_categories') and st.session_state.filter_categories:
        filtered_df = filtered_df[filtered_df['Category'].isin(st.session_state.filter_categories)]
    

    if hasattr(st.session_state, 'filter_manufacturers') and st.session_state.filter_manufacturers:
        filtered_df = filtered_df[filtered_df['Manufacturer'].isin(st.session_state.filter_manufacturers)]
    
    return filtered_df

def create_main_dashboard(filtered_df):
    """Create main dashboard content with filtered data"""
    create_key_metrics(filtered_df)

    col1, col2 = st.columns(2)
    
    with col1:
        create_category_trends(filtered_df)
        create_yoy_growth_chart(filtered_df)
    
    with col2:
        create_manufacturer_analysis(filtered_df)
        create_qoq_growth_chart(filtered_df)
    
    
    create_investor_insights(filtered_df)
    
    
    create_data_table(filtered_df)

def create_key_metrics(filtered_df):
    """Create key metrics with REALISTIC growth calculations"""
    st.subheader("📈 Key Performance Indicators")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_registrations = filtered_df['Registrations'].sum()
        
        # realistic: compare latest year vs previous year
        years = sorted(filtered_df['Year'].unique())
        if len(years) >= 2:
            latest_year = years[-1]
            previous_year = years[-2]
            
            latest_total = filtered_df[filtered_df['Year'] == latest_year]['Registrations'].sum()
            previous_total = filtered_df[filtered_df['Year'] == previous_year]['Registrations'].sum()
            
            if previous_total > 0:
                growth_rate = ((latest_total - previous_total) / previous_total) * 100
                delta_value = f"{growth_rate:+.1f}%"
            else:
                delta_value = "N/A"
        else:
            delta_value = "Single Year"
            
        st.metric(
            label="Total Registrations", 
            value=f"{total_registrations:,}",
            delta=delta_value
        )
    
    with col2:
        avg_yoy_growth = filtered_df['YoY_Growth'].mean()
        if pd.notna(avg_yoy_growth):
            st.metric(
                label="Avg YoY Growth", 
                value=f"{avg_yoy_growth:.1f}%",
                delta=f"Industry Avg" 
            )
        else:
            st.metric("Avg YoY Growth", "N/A", "No Data")
    
    with col3:
        avg_qoq_growth = filtered_df['QoQ_Growth'].mean()
        if pd.notna(avg_qoq_growth):
            st.metric(
                label="Avg QoQ Growth", 
                value=f"{avg_qoq_growth:.1f}%",
                delta=f"Quarterly Avg"  
            )
        else:
            st.metric("Avg QoQ Growth", "N/A", "No Data")
    
    with col4:
        if not filtered_df.empty:
            category_totals = filtered_df.groupby('Category')['Registrations'].sum()
            top_category = category_totals.idxmax()
            market_share = (category_totals[top_category] / category_totals.sum()) * 100
            
            st.metric(
                label="Leading Category", 
                value=top_category,
                delta=f"{market_share:.1f}% share"
            )
        else:
            st.metric("Leading Category", "N/A", "No Data")



def create_category_trends(filtered_df):
    """Create category-wise trend analysis with filtered data"""
    st.subheader("🚲 Vehicle Category Trends")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    
    category_trends = filtered_df.groupby(['Year', 'Category'])['Registrations'].sum().reset_index()
    
    if not category_trends.empty:
        fig = px.line(category_trends, 
                      x='Year', 
                      y='Registrations', 
                      color='Category',
                      title="Registration Trends by Vehicle Category (Filtered)",
                      markers=True)
        
        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="Number of Registrations",
            legend_title="Vehicle Category"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No trend data available for current filters")

def create_yoy_growth_chart(filtered_df):
    """Create YoY growth visualization with filtered data"""
    st.subheader("📊 Year-over-Year Growth Analysis")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    # Calculate YoY growth by category
    yoy_data = filtered_df.groupby(['Year', 'Category'])['YoY_Growth'].mean().reset_index()
    yoy_data = yoy_data.dropna()  
    
    if not yoy_data.empty:
        fig = px.bar(yoy_data, 
                     x='Year', 
                     y='YoY_Growth', 
                     color='Category',
                     title="YoY Growth Rate by Category (Filtered)",
                     barmode='group')
        
        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="YoY Growth (%)",
            legend_title="Vehicle Category"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No YoY growth data available for current filters")

def create_manufacturer_analysis(filtered_df):
    """Create manufacturer-wise analysis with filtered data"""
    st.subheader("🏭 Top Manufacturers Performance")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    top_manufacturers = (filtered_df
                        .groupby('Manufacturer')['Registrations']
                        .sum()
                        .sort_values(ascending=False)
                        .head(10))
    
    if not top_manufacturers.empty:
        fig = px.bar(x=top_manufacturers.values, 
                     y=top_manufacturers.index,
                     orientation='h',
                     title="Top Manufacturers by Total Registrations (Filtered)")
        
        fig.update_layout(
            xaxis_title="Total Registrations",
            yaxis_title="Manufacturer"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No manufacturer data available for current filters")

def create_qoq_growth_chart(filtered_df):
    """Create QoQ growth heatmap with filtered data"""
    st.subheader("🔥 Quarter-over-Quarter Growth")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    qoq_data = (filtered_df.groupby(['Quarter', 'Category'])['QoQ_Growth']
                          .mean()
                          .reset_index()
                          .dropna())
    
    if not qoq_data.empty:
        fig = px.bar(qoq_data, 
                     x='Quarter', 
                     y='QoQ_Growth',
                     color='Category',
                     title="QoQ Growth by Quarter and Category (Filtered)",
                     barmode='group')
        
        fig.update_layout(
            xaxis_title="Quarter",
            yaxis_title="QoQ Growth (%)",
            legend_title="Category"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No QoQ growth data available for current filters")

def create_investor_insights(filtered_df):
    """Create investor-specific insights with filtered data"""
    st.header("💰 Investor Insights")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    # Market opportunity analysis
    st.subheader("🎯 Market Opportunities (Based on Filtered Data)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**🚀 High Growth Segments:**")
        growth_leaders = (filtered_df
                         .groupby('Category')['YoY_Growth']
                         .mean()
                         .dropna()
                         .sort_values(ascending=False))
        
        if not growth_leaders.empty:
            for category, growth in growth_leaders.items():
                if growth > 0:
                    st.success(f"{category}: +{growth:.1f}% YoY")
                else:
                    st.warning(f"{category}: {growth:.1f}% YoY")
        else:
            st.info("No growth data available for current filters")
    
    with col2:
        st.write("**📊 Market Dynamics:**")
        if len(filtered_df) > 0:
            total_by_category = filtered_df.groupby('Category')['Registrations'].sum()
            market_share = (total_by_category / total_by_category.sum() * 100).round(1)
            
            for category, share in market_share.items():
                st.info(f"{category}: {share}% market share")
        else:
            st.info("No market data available for current filters")

def create_data_table(filtered_df):
    """Create interactive data table with filtered data"""
    st.subheader("📋 Detailed Registration Data")
    
    if filtered_df.empty:
        st.warning("⚠️ No data available for selected filters")
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        table_years = sorted(filtered_df['Year'].unique())
        selected_year = st.selectbox("Table Year Filter", 
                                   options=['All'] + table_years,
                                   key="table_year")
    
    with col2:
        table_categories = sorted(filtered_df['Category'].unique())
        selected_category = st.selectbox("Table Category Filter",
                                       options=['All'] + table_categories,
                                       key="table_category")
    
    with col3:
        table_manufacturers = sorted(filtered_df['Manufacturer'].unique())
        selected_manufacturer = st.selectbox("Table Manufacturer Filter",
                                           options=['All'] + table_manufacturers,
                                           key="table_manufacturer")
    
    table_df = st.session_state.df.copy()
    
    if selected_year != 'All':
        table_df = table_df[table_df['Year'] == selected_year]
    if selected_category != 'All':
        table_df = table_df[table_df['Category'] == selected_category]
    if selected_manufacturer != 'All':
        table_df = table_df[table_df['Manufacturer'] == selected_manufacturer]
    
    # Display table
    if not table_df.empty:
        st.dataframe(
            table_df[['Year', 'Quarter', 'Category', 'Manufacturer', 'Registrations', 'YoY_Growth', 'QoQ_Growth']].head(100),
            use_container_width=True
        )
        
        csv = table_df.to_csv(index=False)
        st.download_button(
            label="📥 Download filtered data as CSV",
            data=csv,
            file_name=f'vehicle_registrations_filtered.csv',
            mime='text/csv'
        )
    else:
        st.info("No data available for table display")

import pandas as pd

def analyze_market_trends():
    """Analyze market trends for investor insights"""
    insights = []
    
    insights.append("Market analysis based on current filters")
    insights.append("Real-time insights from filtered dataset")
    insights.append("Dynamic market trends identified")
    
    return insights[:3]
