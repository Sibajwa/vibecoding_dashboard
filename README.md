# 🚀 Agentic Campaign Optimization Engine

A comprehensive Streamlit application demonstrating how AI agents can autonomously analyze marketing data, identify underperforming campaigns, generate optimized ad copy, and intelligently reallocate budgets.

## 📋 Project Overview

This workshop application showcases the power of agentic AI in marketing optimization through four interactive modules:

1. **📊 Campaign Dashboard** - Real-time overview of marketing performance metrics
2. **🔍 Anomaly Detection** - Automatically identifies underperforming audience segments
3. **🤖 Creative Optimization** - AI-powered ad copy generation for struggling segments
4. **💰 Budget Reallocation** - Intelligent budget redistribution to maximize ROI

## 🏗️ Project Structure

```
Agentic AI Session/
├── main.py                  # Main Streamlit application (4 pages)
├── data_generator.py        # Dummy data generation & Excel export
├── utils.py                 # Utility functions for analysis
├── config.py                # Configuration & constants
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── marketing_data.xlsx     # Generated sample data (auto-created)
```

### File Descriptions

- **main.py** (630 lines)
  - Core Streamlit application with 4 interactive pages
  - Session state management for data persistence
  - Real-time Plotly visualizations
  - Educational markdown explanations

- **data_generator.py** (130 lines)
  - Generates realistic 500+ row marketing dataset
  - Includes intentional underperformers for demo purposes
  - Exports to Excel format
  - Realistic metrics: CTR, CPA, ROAS, Revenue

- **utils.py** (150 lines)
  - `get_underperformers()` - Identifies struggling segments
  - `get_top_performers()` - Finds high-ROI segments
  - `calculate_budget_reallocation()` - Computes budget shifts
  - Formatting helpers for currency & percentages

- **config.py** (50 lines)
  - Centralized configuration constants
  - Performance thresholds
  - Color schemes
  - Revenue assumptions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "c:\Users\sibajwa\Desktop\Agentic AI Session"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate      # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`

## 📊 Data Schema

The generated marketing dataset contains 500+ campaigns with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| Campaign_ID | str | Unique campaign identifier (e.g., CAMP_0001) |
| Date | str | Campaign date (YYYY-MM-DD) |
| Platform | str | Ad platform (Meta, Google, LinkedIn) |
| Audience_Segment | str | Target demographic segment |
| Creative_Name | str | Ad creative/copy variant name |
| Spend | float | Budget spent ($) |
| Impressions | int | Number of ad impressions |
| Clicks | int | Number of clicks |
| Conversions | int | Number of conversions |
| CTR_Percent | float | Click-through rate (%) |
| CPA | float | Cost per acquisition ($) |
| ROAS | float | Return on ad spend (ratio) |
| Revenue | float | Total revenue generated ($) |

### Intentional Data Skewing

The data generator intentionally creates 2 underperforming segments:
- **Tech Bros 25-34**: CTR 0.1-0.3%, Conversions 0.5-2%
- **Soccer Moms 35-45**: CTR 0.1-0.3%, Conversions 0.5-2%

All other segments perform normally (0.8-2.5% CTR, 3-8% conversion rate). This ensures the agent has obvious underperformers to demonstrate on.

## 🎯 Key Features

### Page 1: Campaign Dashboard
- **KPI Cards**: Total spend, impressions, CTR, CPA, revenue
- **Interactive Charts**:
  - Spend vs Conversions by Platform
  - CPA by Segment (worst performers)
  - CTR by Platform
  - Budget distribution pie chart
- **Educational Markdown**: Explains what the agent monitors

### Page 2: Anomaly Detection
- **Auto-Detection**: Flags segments with CPA > $50 or CTR < 0.5%
- **Underperformer Table**: Detailed metrics for each flagged segment
- **Visual Comparison**: CPA rankings with threshold line
- **Why It Matters**: Context on what makes a segment underperform

### Page 3: Creative Optimization
- **Segment Selection**: Dropdown for choosing underperformers
- **Performance Metrics**: Current CPA, CTR, revenue for selected segment
- **AI Analysis**: Explains *why* the segment is underperforming
- **Generated Variants**: 3 AI-optimized ad copy alternatives:
  - Variant A: Benefit-focused messaging
  - Variant B: Urgency/FOMO-driven
  - Variant C: Social proof-based
- **Next Steps**: A/B testing recommendations

### Page 4: Budget Reallocation
- **Impact Projection**: Shows expected conversions and revenue increase
- **Budget Comparison Chart**: Current vs. recommended allocation
- **Detailed Table**: Shows budget shifts for each segment
- **Implementation Plan**: Phased approach (immediate, week 1, week 2+)
- **Risk Mitigation**: Guidelines for safe reallocation

## 🔧 Configuration

Edit `config.py` to customize:

```python
NUM_CAMPAIGNS = 500                    # Dataset size
PLATFORMS = ["Meta", "Google", "LinkedIn"]
AUDIENCE_SEGMENTS = [...]              # Add more segments

UNDERPERFORMER_CPA_THRESHOLD = 50      # High CPA threshold ($)
UNDERPERFORMER_CTR_THRESHOLD = 0.5     # Low CTR threshold (%)
BUDGET_REALLOCATION_PERCENTAGE = 0.20  # 20% budget shift
AVERAGE_REVENUE_PER_CONVERSION = 150   # Revenue per conversion ($)
```

## 📈 Data Generation

To regenerate the marketing dataset:

```bash
python data_generator.py
```

This will:
1. Generate 500 realistic campaigns
2. Create intentional underperformers
3. Calculate all metrics (CTR, CPA, ROAS)
4. Export to `marketing_data.xlsx`
5. Print data summary and statistics

## 🎨 Styling & UI

The application uses:
- **Streamlit Native Components**: Columns, expanders, metrics, tabs
- **Plotly Express/Graph Objects**: Interactive visualizations
- **Custom CSS**: Enhanced styling with metric cards and color schemes
- **Color Scheme**:
  - 🟢 Green (#10B981): Good performance
  - 🔴 Red (#EF4444): Underperformance
  - 🔵 Blue (#3B82F6): Information
  - Gray (#6B7280): Neutral

## 📚 Educational Value

Each page includes:
- **Context Boxes**: Explain what the agent is doing
- **Detailed Analysis**: Why metrics matter
- **Process Explanation**: How optimization decisions are made
- **Best Practices**: Actionable recommendations
- **Implementation Guidance**: Practical next steps

Perfect for:
- AI workshop demonstrations
- Marketing team training
- Investor pitches on agent capabilities
- Case studies on AI-driven optimization

## 🔄 Workflow Example

1. **User opens Dashboard** → Sees overall campaign health
2. **User checks Anomaly Detection** → Finds 2-3 underperforming segments
3. **User runs AI Agent on 1 segment** → Gets analysis + 3 ad copy variants
4. **User reviews Budget Reallocation** → Sees projected +45% revenue increase
5. **User approves plan** → In production, budgets auto-update in ad platforms

## 🚀 Future Enhancements

Potential additions for production use:
- Real API integration (Meta, Google Ads)
- Historical trend analysis
- Predictive modeling with scikit-learn
- Automated A/B testing framework
- Email alerts for anomalies
- Multi-user collaboration
- Advanced segmentation (lookalike audiences)
- Attribution modeling

## 📋 Requirements

See `requirements.txt`:
- streamlit >= 1.28.0
- pandas >= 1.5.0
- plotly >= 5.14.0
- numpy >= 1.23.0
- openpyxl >= 3.10.0 (for Excel export)

## 🐛 Troubleshooting

**Issue**: "ModuleNotFoundError: No module named 'streamlit'"
- Solution: `pip install -r requirements.txt`

**Issue**: Charts not displaying
- Solution: Ensure Plotly is installed: `pip install plotly>=5.14.0`

**Issue**: Excel export fails
- Solution: Install openpyxl: `pip install openpyxl`

**Issue**: App runs slow
- Solution: Reduce NUM_CAMPAIGNS in config.py or upgrade RAM

## 📄 License

Created for educational and workshop purposes. Modify freely for your use case.

## 👤 Author

Built as a demonstration of agentic AI in marketing optimization for AI workshop 2025.

---

**Questions?** Review the educational markdown sections in each page of the app!
