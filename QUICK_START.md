# Quick Start Guide - Bellevue TDM Data Explorer

## 🚀 Get Started in 3 Steps

### Step 1: Install Requirements
```bash
pip install streamlit plotly pandas
```

### Step 2: Run the Application
```bash
streamlit run tdm_visualization_app.py
```
or
```bash
./run_tdm_app.sh
```

### Step 3: Explore!
The dashboard opens automatically at: http://localhost:8501

## 📊 What You Can Do

### Browse Data
- **36 Interactive Charts** from the TDM White Paper
- **7 Dataset Categories** organized by source
- **Time Series** (2010-2024) and **Comparisons**

### Analyze Trends
- Hover over charts for exact values
- Toggle series on/off using legend
- Compare Bellevue vs. King County vs. Washington

### Export Data
- Download complete dataset (JSON)
- Export category data (CSV)
- Share insights and findings

## 🎯 Dashboard Sections

### Sidebar (Left)
- **Category Selection**: Choose dataset type
- **Chart Selection**: Pick specific chart
- **Display Options**: Customize view
- **Export Tools**: Download data

### Main Area (Center)
- **Interactive Chart**: Visualize data
- **Context Information**: Understand the data
- **Key Statistics**: See summary metrics
- **Data Table**: View raw numbers (optional)

### Information Sections
- **About This White Paper**: Background & purpose
- **Comprehensive Plan Goals**: Policy context
- **Key Insights & Trends**: Analysis highlights

## 📈 Dataset Categories

1. **ACS - Resident Data** (where people live)
   - Charts 1-6

2. **ACS - Commuter Data** (where people work)
   - Charts 7-12

3. **ACS - Comprehensive** (detailed breakdown)
   - Charts 13-18

4. **ACS - 5-Year** (smoothed trends)
   - Charts 19-25

5. **CTR - Non-Drive Alone** (program rates)
   - Charts 27-31

6. **CTR - VMT** (vehicle miles traveled)
   - Charts 32, 35-36

7. **CTR - Methodology** (weighted vs unweighted)
   - Charts 33-34

## 💡 Pro Tips

### Finding Specific Data
1. Select category from dropdown
2. Choose chart from list
3. Enable "Show Data Table" for exact values

### Comparing Over Time
- Look for time series charts (lines with markers)
- Note the COVID-19 marker (red dashed line at 2020)
- Check statistics for change from first to last

### Understanding COVID Impact
- 2021 shows dramatic shifts
- Work-from-home increased from 1.3% to 48%
- Interpret post-2020 data with this context

### Exporting Your Work
1. Use sidebar download buttons
2. JSON = complete dataset
3. CSV = current category only

## 🔍 Key Metrics Explained

### SOV / Drive Alone
Single-Occupancy Vehicle - one person driving alone

### Non-Drive Alone
All modes except SOV (transit, carpool, walk, bike, WFH)

### Mode Share
Percentage of commuters using each transportation mode

### VMT
Vehicle Miles Traveled - total distance driven

## ⚠️ Important Notes

### Data Sources
- **ACS**: Annual Census survey data
- **CTR**: Biennial employer program data
- Different methodologies = different coverage

### Time Periods
- Most data: 2010-2024
- CTR historical: 1993-2022
- 2020 data often incomplete

### Geographic Levels
- **Bellevue**: City limits
- **King County**: Full county
- **Washington**: Entire state

## 🎨 Chart Types

### Line Charts
- Time series over years
- Multiple series for comparison
- Hover for exact values

### Bar Charts
- Category comparisons
- Grouped for multiple series
- Click legend to filter

### Pie Charts
- Single year breakdowns
- Mode share percentages
- Click to isolate segments

## 📱 Navigation Tips

### Keyboard Shortcuts
- **Tab**: Navigate between controls
- **Enter**: Activate dropdowns/buttons
- **Esc**: Close expandable sections

### Mouse Actions
- **Hover**: See data values
- **Click Legend**: Show/hide series
- **Scroll**: Navigate page
- **Drag**: Pan charts (if zoomable)

## 🔧 Troubleshooting

### App Won't Start
```bash
# Check if port is available
lsof -i :8501

# Use different port if needed
streamlit run tdm_visualization_app.py --server.port 8502
```

### Charts Not Displaying
- Refresh browser (Ctrl+R / Cmd+R)
- Clear Streamlit cache: Press 'C' in terminal
- Check console for errors

### Data Not Loading
- Ensure `tdm_chart_data.json` is present
- Verify file permissions
- Check file is not corrupted

## 📚 Learn More

### Resources
- Full README.md for complete documentation
- Comprehensive Plan for policy context
- White Paper for detailed methodology

### Data Sources
- census.gov - American Community Survey
- wsdot.wa.gov - CTR Program
- cityofbellevue.gov - Local data

## 🎯 Use Cases

### Policy Makers
- Track progress toward TDM goals
- Evaluate program effectiveness
- Compare regional performance

### Planners
- Analyze long-term trends
- Understand mode shifts
- Project future patterns

### Researchers
- Access complete dataset
- Export for further analysis
- Cite official sources

### Public
- Learn about commute patterns
- Understand local transportation
- Explore interactive data

## 📞 Need Help?

### Quick Fixes
1. Restart the application
2. Clear browser cache
3. Check Python/package versions
4. Verify file locations

### Still Stuck?
- Check README.md for detailed troubleshooting
- Review Streamlit documentation
- Ensure all dependencies installed

---

**Ready to Explore?**

Run the app and start discovering Bellevue's transportation data!

```bash
streamlit run tdm_visualization_app.py
```

🚌 Happy Analyzing! 📊
