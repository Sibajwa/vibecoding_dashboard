# Configuration file for Agentic Campaign Optimization Engine
"""
Central configuration for the application including constants, colors, and settings.
"""

# App Configuration
APP_NAME = "🚀 Agentic Campaign Optimization Engine"
APP_DESCRIPTION = "AI-Powered Marketing Data Analysis & Budget Optimization"

# Data Configuration
NUM_CAMPAIGNS = 500
PLATFORMS = ["Meta", "Google", "LinkedIn"]
AUDIENCE_SEGMENTS = [
    "Tech Bros 25-34",
    "Soccer Moms 35-45",
    "Gen Z Gamers 18-24",
    "Business Executives 45-55",
    "Fitness Enthusiasts 20-35",
    "Parents with Kids 30-40",
    "Retirees 60+",
    "College Students 18-22",
    "Freelancers 25-40",
    "Fashion Lovers 20-30",
]

# Performance Thresholds
UNDERPERFORMER_CPA_THRESHOLD = 50  # $ per acquisition
UNDERPERFORMER_CTR_THRESHOLD = 0.5  # % click-through rate
HIGH_PERFORMER_THRESHOLD = 25  # $ CPA

# Budget Reallocation Configuration
BUDGET_REALLOCATION_PERCENTAGE = 0.20  # 20% from underperformers
TOP_PERFORMERS_TO_RECEIVE = 3

# Styling Colors
COLOR_GOOD = "#10B981"  # Green
COLOR_BAD = "#EF4444"   # Red
COLOR_NEUTRAL = "#6B7280"  # Gray
COLOR_INFO = "#3B82F6"  # Blue

# Revenue Assumptions
AVERAGE_REVENUE_PER_CONVERSION = 150  # $ per conversion
