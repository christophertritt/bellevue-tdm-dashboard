import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import json
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Bellevue TDM White Paper Data Explorer",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .context-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
    .chart-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #333;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
    }
    .data-source {
        font-size: 0.85rem;
        color: #999;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)

# Load chart data
@st.cache_data
def load_chart_data():
    with open('/home/claude/tdm_chart_data.json', 'r') as f:
        return json.load(f)

# Load data
chart_data = load_chart_data()

# Header
st.markdown('<div class="main-header">🚌 Bellevue TDM White Paper Data Explorer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Transportation Demand Management Performance Data & Analysis</div>', unsafe_allow_html=True)

# Context information
with st.expander("ℹ️ About This White Paper", expanded=False):
    st.markdown("""
    ### Purpose
    This white paper summarizes quantitative performance measurement methods and data for the City of Bellevue's 
    Transportation Demand Management (TDM) program:
    
    - **Presents** the best performance data available for the TDM program
    - **Describes** performance measurement methods
    - **Compares** Bellevue to regional neighbors
    - **Quantifies** TDM program results (e.g., roadway space freed up)
    - **Tracks** progress toward drive-alone rate reduction goals
    - **Documents** participation levels and program engagement
    
    ### Data Sources
    - **American Community Survey (ACS)**: U.S. Census Bureau data
    - **Commute Trip Reduction (CTR)**: Washington State program data
    - Time periods: 2010-2024 (with COVID-19 impacts noted)
    
    ### Important Note on COVID-19 Impact
    In 2021, 48% of Bellevue workers worked from home, up from 1.3% in 2016. This dramatic shift affects 
    data interpretation, especially for surveys conducted during or after the pandemic onset.
    """)

# Sidebar navigation
st.sidebar.title("📊 Navigation")
st.sidebar.markdown("---")

# Dataset categories
dataset_categories = {
    "ACS - Resident Data (1-Year)": list(range(1, 7)),
    "ACS - Commuter Data (1-Year)": list(range(7, 13)),
    "ACS - Commuter Data (All)": list(range(13, 19)),
    "ACS - Commuter Data (5-Year)": list(range(19, 26)),
    "CTR - Non-Drive Alone Rates": [27, 28, 29, 30, 31],
    "CTR - VMT Analysis": [32, 35, 36],
    "CTR - Weighted vs Unweighted": [33, 34]
}

selected_category = st.sidebar.selectbox(
    "Select Dataset Category",
    options=list(dataset_categories.keys()),
    index=0
)

# Chart selection within category
available_charts = dataset_categories[selected_category]
chart_options = {f"Chart {i}: {chart_data[f'chart_{i}']['title'][:50]}...": i 
                 for i in available_charts}

selected_chart_name = st.sidebar.selectbox(
    "Select Specific Chart",
    options=list(chart_options.keys())
)
selected_chart_num = chart_options[selected_chart_name]

# Display options
st.sidebar.markdown("---")
st.sidebar.subheader("Display Options")
show_data_table = st.sidebar.checkbox("Show Data Table", value=False)
show_statistics = st.sidebar.checkbox("Show Statistics", value=True)
chart_height = st.sidebar.slider("Chart Height", 400, 800, 500, 50)

# Get selected chart data
selected_data = chart_data[f'chart_{selected_chart_num}']

# Main content area
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown(f'<div class="chart-title">{selected_data["title"]}</div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="data-source">Chart {selected_chart_num} of 36</div>', unsafe_allow_html=True)

# Context based on category
context_info = {
    "ACS - Resident Data (1-Year)": {
        "source": "American Community Survey (C08301)",
        "description": "Mode share data for Bellevue residents (where they live)",
        "time_period": "2010-2024",
        "notes": "Shows how Bellevue residents commute, regardless of where they work"
    },
    "ACS - Commuter Data (1-Year)": {
        "source": "American Community Survey (C08601)",
        "description": "Mode share data for people who work in Bellevue (commuters)",
        "time_period": "2010-2024",
        "notes": "Shows how people who work in Bellevue commute, regardless of where they live"
    },
    "ACS - Commuter Data (All)": {
        "source": "American Community Survey (DP03)",
        "description": "Comprehensive commuter data for Bellevue workers",
        "time_period": "2010-2024",
        "notes": "Detailed mode share breakdown for Bellevue workforce"
    },
    "ACS - Commuter Data (5-Year)": {
        "source": "American Community Survey (DP03, 5-Year)",
        "description": "Five-year rolling average of commuter data",
        "time_period": "2010-2023",
        "notes": "Smoothed trends using 5-year estimates for greater statistical reliability"
    },
    "CTR - Non-Drive Alone Rates": {
        "source": "Washington State Commute Trip Reduction Program",
        "description": "Non-drive alone rates from CTR program worksites",
        "time_period": "1993-2022",
        "notes": "Based on employer surveys at large worksites (>100 employees in urban areas)"
    },
    "CTR - VMT Analysis": {
        "source": "Washington State CTR Program",
        "description": "Vehicle Miles Traveled (VMT) per commute trip",
        "time_period": "2007-2022",
        "notes": "Tracks average distance and total VMT for CTR program participants"
    },
    "CTR - Weighted vs Unweighted": {
        "source": "Washington State CTR Program",
        "description": "Comparison of weighted and unweighted program metrics",
        "time_period": "2007-2022",
        "notes": "Weighted data accounts for worksite size; unweighted treats all sites equally"
    }
}

# Display context
if selected_category in context_info:
    info = context_info[selected_category]
    st.markdown(f"""
    <div class="context-box">
        <strong>📋 Data Source:</strong> {info['source']}<br>
        <strong>📊 Description:</strong> {info['description']}<br>
        <strong>📅 Time Period:</strong> {info['time_period']}<br>
        <strong>📝 Notes:</strong> {info['notes']}
    </div>
    """, unsafe_allow_html=True)

# Create visualization
fig = go.Figure()

# Determine if this is a time series or comparison chart
has_time_series = any(
    len(series['x_values']) > 3 and 
    all(isinstance(x, (int, float)) and 2000 <= x <= 2025 for x in series['x_values'][:5] if isinstance(x, (int, float)))
    for series in selected_data['series']
)

if has_time_series:
    # Time series chart
    for series in selected_data['series']:
        if series['x_values'] and series['y_values']:
            # Convert to percentages if values are between 0 and 1
            y_values = series['y_values']
            if all(isinstance(y, (int, float)) and 0 <= y <= 1 for y in y_values):
                y_values = [y * 100 for y in y_values]
            
            fig.add_trace(go.Scatter(
                x=series['x_values'],
                y=y_values,
                mode='lines+markers',
                name=series['name'],
                line=dict(width=3),
                marker=dict(size=8),
                hovertemplate='<b>%{fullData.name}</b><br>' +
                             'Year: %{x}<br>' +
                             'Value: %{y:.1f}%<br>' +
                             '<extra></extra>'
            ))
    
    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Percentage",
        hovermode='x unified',
        yaxis=dict(ticksuffix='%')
    )
    
    # Add COVID-19 annotation
    fig.add_vline(x=2020, line_dash="dash", line_color="red", opacity=0.5,
                  annotation_text="COVID-19 Pandemic", annotation_position="top")

else:
    # Bar or pie chart for comparisons
    if len(selected_data['series']) == 1 and len(selected_data['series'][0]['x_values']) > 1:
        # Single series - likely a breakdown chart
        series = selected_data['series'][0]
        
        # Check if pie chart is appropriate
        if len(series['x_values']) <= 8:
            # Pie chart
            fig = go.Figure(data=[go.Pie(
                labels=series['x_values'],
                values=series['y_values'],
                hovertemplate='<b>%{label}</b><br>' +
                             'Value: %{value:.1f}%<br>' +
                             'Share: %{percent}<br>' +
                             '<extra></extra>',
                textinfo='label+percent',
                textposition='auto'
            )])
        else:
            # Bar chart
            y_values = series['y_values']
            if all(isinstance(y, (int, float)) and 0 <= y <= 1 for y in y_values):
                y_values = [y * 100 for y in y_values]
            
            fig = go.Figure(data=[go.Bar(
                x=series['x_values'],
                y=y_values,
                text=[f'{y:.1f}%' for y in y_values],
                textposition='auto',
                hovertemplate='<b>%{x}</b><br>' +
                             'Value: %{y:.1f}%<br>' +
                             '<extra></extra>'
            )])
            
            fig.update_layout(
                xaxis_title="Category",
                yaxis_title="Percentage",
                yaxis=dict(ticksuffix='%')
            )
    else:
        # Multiple series comparison
        for series in selected_data['series']:
            if series['x_values'] and series['y_values']:
                y_values = series['y_values']
                if all(isinstance(y, (int, float)) and 0 <= y <= 1 for y in y_values):
                    y_values = [y * 100 for y in y_values]
                
                fig.add_trace(go.Bar(
                    x=series['x_values'],
                    y=y_values,
                    name=series['name'],
                    text=[f'{y:.1f}%' for y in y_values],
                    textposition='auto',
                    hovertemplate='<b>%{fullData.name}</b><br>' +
                                 '%{x}: %{y:.1f}%<br>' +
                                 '<extra></extra>'
                ))
        
        fig.update_layout(
            barmode='group',
            xaxis_title="Category",
            yaxis_title="Percentage",
            yaxis=dict(ticksuffix='%')
        )

# Common layout settings
fig.update_layout(
    height=chart_height,
    template='plotly_white',
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    ),
    font=dict(size=12)
)

# Display chart
st.plotly_chart(fig, use_container_width=True)

# Statistics section
if show_statistics and selected_data['series']:
    st.markdown("### 📈 Key Statistics")
    
    stats_cols = st.columns(len(selected_data['series']))
    
    for idx, series in enumerate(selected_data['series']):
        if series['y_values']:
            with stats_cols[idx]:
                y_vals = [y for y in series['y_values'] if isinstance(y, (int, float))]
                if y_vals:
                    # Convert to percentages if needed
                    if all(0 <= y <= 1 for y in y_vals):
                        y_vals = [y * 100 for y in y_vals]
                    
                    st.markdown(f"**{series['name'] if series['name'] else 'Data'}**")
                    st.metric("Average", f"{sum(y_vals)/len(y_vals):.1f}%")
                    st.metric("Maximum", f"{max(y_vals):.1f}%")
                    st.metric("Minimum", f"{min(y_vals):.1f}%")
                    
                    if len(y_vals) > 1:
                        change = y_vals[-1] - y_vals[0]
                        st.metric("Change (First to Last)", 
                                 f"{abs(change):.1f}%", 
                                 delta=f"{change:.1f}%",
                                 delta_color="inverse" if "SOV" in series['name'] or "Drive Alone" in selected_data['title'] else "normal")

# Data table section
if show_data_table:
    st.markdown("### 📋 Raw Data")
    
    for series in selected_data['series']:
        if series['x_values'] and series['y_values']:
            st.markdown(f"**{series['name'] if series['name'] else 'Data Series'}**")
            
            # Create DataFrame
            y_display = series['y_values'].copy()
            if all(isinstance(y, (int, float)) and 0 <= y <= 1 for y in y_display):
                y_display = [f"{y*100:.2f}%" for y in y_display]
            
            df = pd.DataFrame({
                'X': series['x_values'],
                'Value': y_display
            })
            
            st.dataframe(df, use_container_width=True)

# Comprehensive Plan Goals
st.markdown("---")
with st.expander("🎯 Comprehensive Plan TDM Goals (2044)", expanded=False):
    st.markdown("""
    The City of Bellevue's 2044 Comprehensive Plan includes 12 TDM goals:
    
    1. **TR-4**: Establish targets to increase non-drive-alone mode trips
    2. **TR-5**: Periodically evaluate progress toward mode share targets
    3. **TR-6**: Coordinate with Eastside jurisdictions on TDM strategies
    4. **TR-7**: Require large employers to implement CTR programs
    5. **TR-8**: Encourage peak period trip reduction through flexible work
    6. **TR-9**: Maintain comprehensive TDM program for city employees
    7. **TR-10**: Promote mobility options in new development design
    8. **TR-11**: Require TDM programs for high-impact developments
    9. **TR-12**: Provide outreach on driving alternatives
    10. **TR-13**: Evaluate car-sharing and micromobility programs
    11. **TR-14**: Support federal/state tax policies for transit
    12. **TR-15**: Assist small employers with TDM programs
    13. **TR-16**: Support transportation management associations
    """)

# Additional insights
st.markdown("---")
st.markdown("### 💡 Key Insights & Trends")

insights_col1, insights_col2 = st.columns(2)

with insights_col1:
    st.markdown("""
    **📉 Drive Alone Trends**
    - Pre-COVID steady decline in single-occupancy vehicle (SOV) use
    - Dramatic 2021 drop due to work-from-home surge
    - Partial recovery in 2022-2024 but not to pre-pandemic levels
    - Bellevue consistently performs better than Washington State average
    """)

with insights_col2:
    st.markdown("""
    **🚌 Transit & Alternative Modes**
    - Transit use significantly impacted by pandemic
    - Work-from-home emerged as major "mode" post-2020
    - Regional comparison shows Bellevue competitive with King County
    - CTR program shows long-term effectiveness at large worksites
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9rem;'>
    <strong>City of Bellevue Transportation Demand Management White Paper, 2025</strong><br>
    Data Sources: U.S. Census American Community Survey (ACS) | Washington State Commute Trip Reduction (CTR) Program<br>
    Interactive Dashboard Created: December 2025
</div>
""", unsafe_allow_html=True)

# Download data option
st.sidebar.markdown("---")
st.sidebar.markdown("### 📥 Export Data")

if st.sidebar.button("Download All Chart Data (JSON)"):
    st.sidebar.download_button(
        label="💾 Download JSON",
        data=json.dumps(chart_data, indent=2),
        file_name="bellevue_tdm_data.json",
        mime="application/json"
    )

# Create summary CSV for selected category
def create_category_csv(category_name, chart_nums):
    csv_data = []
    for num in chart_nums:
        chart = chart_data[f'chart_{num}']
        for series in chart['series']:
            for x, y in zip(series['x_values'], series['y_values']):
                csv_data.append({
                    'Chart': num,
                    'Title': chart['title'],
                    'Series': series['name'],
                    'X': x,
                    'Y': y
                })
    return pd.DataFrame(csv_data).to_csv(index=False)

csv_data = create_category_csv(selected_category, dataset_categories[selected_category])
st.sidebar.download_button(
    label=f"📊 Download {selected_category} (CSV)",
    data=csv_data,
    file_name=f"bellevue_tdm_{selected_category.lower().replace(' ', '_').replace('-', '_')}.csv",
    mime="text/csv"
)
