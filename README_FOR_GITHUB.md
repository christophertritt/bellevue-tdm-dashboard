# 🚌 Bellevue TDM Dashboard

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Interactive visualization tool for the City of Bellevue's Transportation Demand Management (TDM) White Paper data. Explore 36 datasets spanning 2010-2024, including American Community Survey and Commute Trip Reduction program data.

![Dashboard Preview](https://via.placeholder.com/800x400/1f77b4/ffffff?text=Dashboard+Preview)

## ✨ Features

- 📊 **36 Interactive Charts** - Complete visualization of TDM performance data
- 🎯 **7 Dataset Categories** - Organized by data source and type
- 📈 **Time Series Analysis** - Track trends from 2010-2024
- 🌍 **Regional Comparisons** - Bellevue vs. King County vs. Washington State
- 💾 **Data Export** - Download as JSON or CSV
- 📱 **Responsive Design** - Works on desktop and mobile
- 🔍 **Interactive Filters** - Explore data your way

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/bellevue-tdm-dashboard.git
cd bellevue-tdm-dashboard
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run tdm_visualization_app.py
```

Or use the convenience script:
```bash
./run_tdm_app.sh
```

4. **Access the dashboard**
Open your browser to: http://localhost:8501

## 📊 Dataset Overview

### American Community Survey (ACS) Data
- **Resident Data** (Charts 1-6): Mode share for Bellevue residents
- **Commuter Data** (Charts 7-12): Mode share for Bellevue workers
- **Comprehensive Data** (Charts 13-18): Detailed breakdown
- **5-Year Estimates** (Charts 19-25): Smoothed trends

### Commute Trip Reduction (CTR) Program Data
- **Non-Drive Alone Rates** (Charts 27-31): Program effectiveness
- **VMT Analysis** (Charts 32, 35-36): Vehicle miles traveled
- **Methodology** (Charts 33-34): Weighted vs. unweighted

**Total**: 36 charts | 15 years | 2,000+ data points

See [DATASET_CATALOG.md](DATASET_CATALOG.md) for complete details.

## 🎯 Use Cases

### For Policy Makers
- Track progress toward TDM goals
- Evaluate program effectiveness
- Make data-driven decisions

### For Planners
- Analyze transportation trends
- Forecast future patterns
- Compare regional performance

### For Researchers
- Access comprehensive datasets
- Study COVID-19 impacts
- Compare methodologies

### For the Public
- Understand commute patterns
- Explore local transportation data
- Learn about TDM initiatives

## 📱 Dashboard Features

### Navigation
- **Sidebar**: Select categories and charts
- **Display Options**: Toggle tables, statistics, chart heights
- **Export Tools**: Download data in multiple formats

### Visualizations
- **Line Charts**: Time series trends with regional comparison
- **Bar Charts**: Category breakdowns and comparisons
- **Pie Charts**: Mode share distributions
- **Statistics**: Average, max, min, and change metrics

### Context
- Data source information
- Time period specifications
- COVID-19 impact notes
- Comprehensive Plan integration

## 📚 Documentation

- [Quick Start Guide](QUICK_START.md) - Get up and running fast
- [Dataset Catalog](DATASET_CATALOG.md) - Complete data reference
- [Contributing Guidelines](CONTRIBUTING.md) - How to contribute

## 🔍 Key Insights

### Pre-COVID Trends (2010-2019)
- Steady decline in single-occupancy vehicle use
- Gradual increase in transit adoption
- Minimal work-from-home (1-2%)

### COVID-19 Impact (2020-2021)
- Work-from-home surged to 48% (from 1.3%)
- Dramatic drop in drive-alone rates
- Significant transit decline

### Recovery Period (2022-2024)
- Partial SOV recovery to 50-54%
- WFH stabilizing at 20-30%
- Emergence of hybrid work patterns

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas
- **Language**: Python 3.8+

## 📦 Repository Structure

```
bellevue-tdm-dashboard/
├── tdm_visualization_app.py    # Main application
├── tdm_chart_data.json         # Complete dataset
├── requirements.txt            # Python dependencies
├── run_tdm_app.sh             # Launch script
├── README.md                   # This file
├── QUICK_START.md             # Quick reference
├── DATASET_CATALOG.md         # Data documentation
├── CONTRIBUTING.md            # Contribution guide
├── LICENSE                    # MIT License
└── .gitignore                 # Git ignore rules
```

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute
- 🐛 Report bugs
- 💡 Suggest features
- 📝 Improve documentation
- 🔧 Submit pull requests

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

Data sources (ACS and CTR) are public domain.

## 🙏 Acknowledgments

- **City of Bellevue** - Transportation Demand Management Program
- **U.S. Census Bureau** - American Community Survey data
- **Washington State DOT** - Commute Trip Reduction Program

## 📞 Support

- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Questions**: Open a discussion in GitHub Discussions
- **Documentation**: Check the docs folder for detailed guides

## 🔮 Roadmap

- [ ] Mobile app version
- [ ] Predictive modeling features
- [ ] API endpoints
- [ ] PDF report generation
- [ ] Multi-language support
- [ ] Real-time data integration

## 📊 Data Sources

### American Community Survey
- **Agency**: U.S. Census Bureau
- **Website**: census.gov
- **Update Frequency**: Annual

### Commute Trip Reduction Program
- **Agency**: Washington State DOT
- **Website**: wsdot.wa.gov/transit/ctR
- **Update Frequency**: Biennial

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

## 📸 Screenshots

<details>
<summary>Click to view screenshots</summary>

### Dashboard Overview
![Overview](https://via.placeholder.com/800x400/1f77b4/ffffff?text=Dashboard+Overview)

### Time Series Analysis
![Time Series](https://via.placeholder.com/800x400/2ca02c/ffffff?text=Time+Series+Chart)

### Regional Comparison
![Comparison](https://via.placeholder.com/800x400/ff7f0e/ffffff?text=Regional+Comparison)

### Data Export
![Export](https://via.placeholder.com/800x400/d62728/ffffff?text=Export+Options)

</details>

## 📈 Project Stats

- **Charts**: 36
- **Time Span**: 2010-2024 (15 years)
- **Data Points**: 2,000+
- **Geographic Levels**: 3 (City, County, State)
- **Data Sources**: 2 (ACS, CTR)

---

**Built with** ❤️ **for the City of Bellevue**

**Maintained by**: [Your Name/Organization]

**Last Updated**: December 2025
