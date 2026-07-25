# 💰 Investment Advisory AI Agent

A beginner-friendly investment recommendation system for banking customers, demonstrating educational principles of portfolio allocation.

> ⚠️ **IMPORTANT:** This is an **educational demonstration only**. It does not provide real financial advice. Always consult a certified financial advisor before making investment decisions.

## Features

✨ **What This App Does:**

- 📝 **Collects User Profile:** Age, income, savings, risk tolerance, and investment goals
- 🧠 **Applies Rule-Based Logic:** Calculates personalized investment allocations
- 📊 **Visual Recommendations:** Displays allocation with interactive pie charts
- 💡 **Easy Explanations:** Breaks down recommendations in simple language
- 📌 **Practical Insights:** Shows monthly investment amounts and key metrics
- ⚖️ **Balanced Approach:** Considers safety, growth, and personal circumstances

## Project Structure

```
Capstone_2507/
├── investment_advisor.py           # Main Streamlit application
├── requirements_investment.txt      # Python dependencies for the Investment Advisor
├── README.md                        # This file (updated)
└── [other project files]
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download

```bash
cd /home/labuser/Capstone_2507
```

### Step 2: Create Virtual Environment (Optional but Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements_investment.txt
```

### Step 4: Run the App

```bash
streamlit run investment_advisor.py
```

The app will open in your default browser at `http://localhost:8501`

## How to Use

### 1. **Enter Your Information** (Left Panel)

Fill in your profile:
- **Age:** Your current age (18-100 years)
- **Monthly Income:** Your gross monthly earnings in ₹
- **Monthly Savings:** Amount you can invest monthly (validated against income)
- **Risk Preference:** Choose between Low, Medium, or High
  - **Low:** Prefer safety, steady returns, low volatility
  - **Medium:** Balance between safety and growth
  - **High:** Want maximum growth, can tolerate market volatility
- **Investment Goal:** Choose Short-term, Medium-term, or Long-term
  - **Short-term:** 1-3 years
  - **Medium-term:** 3-7 years
  - **Long-term:** 7+ years

### 2. **Get Recommendations** (Right Panel)

Click "📊 Get My Recommendation" to receive:
- 📊 **Visual Pie Chart:** Your recommended allocation
- 📋 **Allocation Breakdown:** Percentage for each investment category
- 💰 **Monthly Investment Amounts:** Concrete rupee amounts for each category
- 📈 **Summary Statistics:** Your financial snapshot and key metrics

### 3. **Review Detailed Recommendations** (Tabs)

Click on each investment category tab to see:
- What this investment type is and how it works
- Benefits and advantages
- Important considerations and risks
- Your recommended allocation percentage
- Suggested monthly investment amount

### 4. **Learn More** (Education Section)

Review:
- General investment Do's and Don'ts
- Detailed information for each investment category
- Expected returns, risk levels, and liquidity
- Who should invest in each category

## Investment Categories

### 🏦 Fixed Deposit (FD)
- **Returns:** ~6-7% annually (guaranteed)
- **Risk Level:** Very Low
- **Best For:** Emergency funds, capital preservation
- **Tax:** Interest is taxable income
- **Liquidity:** Can break early with penalty

### 📈 Recurring Deposit (RD)
- **Returns:** ~6-7% annually (guaranteed)
- **Risk Level:** Very Low
- **Best For:** Building savings habit, regular investments
- **Tax:** Interest is taxable income
- **Liquidity:** Fixed tenure (3 months to 10 years)

### 💼 Mutual Funds
- **Returns:** 8-15%+ annually (market-dependent)
- **Risk Level:** Low to High (depends on type)
- **Best For:** Diversified exposure, long-term growth
- **Types:** Equity MF (growth), Debt MF (income), Balanced MF (mixed)
- **Tax:** Long-term capital gains taxed favorably

### 📋 Bonds
- **Returns:** 5-8% annually (varies by type)
- **Risk Level:** Low to Medium
- **Best For:** Income generation, portfolio stability
- **Types:** Government Securities, Corporate Bonds
- **Tax:** Similar to fixed income

### 🚀 Equity
- **Returns:** 10-20%+ annually (highly variable)
- **Risk Level:** High
- **Best For:** Long-term growth, wealth creation
- **Types:** Stocks, Equity Mutual Funds, Index Funds
- **Tax:** Long-term capital gains (₹1L+ taxed at 20%)

## Algorithm Logic

The recommendation engine uses a three-layer approach:

### Layer 1: Age-Based Foundation
```
Age < 30    : High equity (40%), Moderate FD (10%)
Age 30-45   : Balanced (25% equity), Medium FD (15%)
Age 45-60   : Conservative (15% equity), Higher FD (20%)
Age 60+     : Capital preservation (10% equity), High FD (30%)
```

### Layer 2: Risk Tolerance Adjustment
```
Low Risk    : +10% FD/RD, -20% Equity, -5% Mutual Funds
Medium Risk : No change to base allocation
High Risk   : -5% FD/RD each, +20% Equity, +10% Mutual Funds
```

### Layer 3: Time Horizon Adjustment
```
Short-term  : +5% FD/RD/Bonds, -15% Mutual Funds
Medium-term : No additional change
Long-term   : +10% Equity, +5% Mutual Funds, -7% FD
```

## Example Scenarios

### Scenario 1: Young Professional (StartUpper)
- Age: 27 | Income: ₹60,000 | Savings: ₹12,000
- Risk: High | Goal: Long-term
- **Allocation:** 5% FD | 5% RD | 35% MF | 10% Bonds | 45% Equity
- **Reasoning:** Youth provides time to recover from market downturns; long-term horizon supports higher equity exposure

### Scenario 2: Middle-Aged Employee
- Age: 42 | Income: ₹80,000 | Savings: ₹15,000
- Risk: Medium | Goal: Medium-term
- **Allocation:** 15% FD | 15% RD | 25% MF | 20% Bonds | 25% Equity
- **Reasoning:** Balanced approach; some growth potential with capital protection

### Scenario 3: Near-Retiree
- Age: 58 | Income: ₹1,00,000 | Savings: ₹20,000
- Risk: Low | Goal: Short-term
- **Allocation:** 30% FD | 20% RD | 10% MF | 30% Bonds | 10% Equity
- **Reasoning:** Safety is priority; capital preservation for upcoming retirement

## Important Disclaimers

### ⚠️ This is NOT Real Financial Advice

This tool:
- ❌ Does NOT account for tax implications
- ❌ Does NOT consider specific financial products
- ❌ Does NOT account for inflation or market conditions
- ❌ Does NOT provide personalized tax-optimized strategies
- ❌ Does NOT replace a certified financial advisor

This tool:
- ✅ Shows a general educational framework
- ✅ Demonstrates basic portfolio allocation principles
- ✅ Helps understand investment categories
- ✅ Should prompt you to consult an expert

### When to Consult a Real Advisor

You should speak with a certified financial advisor if you:
- Have complex financial situations
- Own real estate or other assets
- Have significant debt
- Work in specific tax situations
- Are planning for retirement soon
- Received a windfall or inheritance
- Have insurance or estate concerns

## Customization

### Modify Risk Profiles
Edit the `get_investment_allocation()` function in `app.py`:

```python
# Example: Adjust equity for high-risk profiles
if risk_preference == 'High':
    allocation['Equity'] = base_equity + 25  # Increase from +20 to +25
```

### Change Color Scheme
Edit the pie chart colors in the `tab2` section:

```python
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
```

### Add More Input Factors
Extend the `get_investment_allocation()` function with new parameters and adjust the logic accordingly.

## Future Enhancements

Potential improvements for a production version:

1. **Real Financial Data**
   - Connect to actual investment APIs
   - Show real fund performances
   - Provide live market data

2. **Advanced Logic**
   - Machine learning for better predictions
   - Consideration of inflation
   - Tax-optimized recommendations

3. **User Management**
   - Save recommendation history
   - Track portfolio performance
   - Personalized alerts

4. **Regulatory Integration**
   - KYC (Know Your Customer) verification
   - Real SEBI-regulated recommendations
   - Compliance checks

5. **Educational Content**
   - Video tutorials on investing
   - Glossary of financial terms
   - Interactive quizzes

## Troubleshooting

### App won't start
```bash
# Ensure all dependencies are installed
pip install --upgrade -r requirements.txt

# Clear Streamlit cache
streamlit cache clear

# Run again
streamlit run app.py
```

### Dependencies issues
```bash
# Try installing specific versions
pip install streamlit==1.28.1 pandas==2.0.3 matplotlib==3.7.2 numpy==1.24.3
```

### Port already in use
```bash
# Run on different port
streamlit run app.py --server.port 8502
```

## Learning Resources

### Investment Basics
- [BSE India - Learn to Invest](https://www.bseindia.com/)
- [NSE CONNECT - Educational Hub](https://www.nseindia.com/)
- [SEBI - Investor Awareness](https://www.sebi.gov.in/)

### Streamlit Documentation
- [Streamlit Official Docs](https://docs.streamlit.io/)
- [Streamlit Community](https://discuss.streamlit.io/)

### Python Learning
- [Python.org - Official Site](https://www.python.org/)
- [Real Python - Tutorials](https://realpython.com/)

## License

This educational project is provided as-is for learning purposes.

## Disclaimer

```
EDUCATIONAL PURPOSE ONLY
This application demonstrates basic principles of investment allocation
and is NOT intended to provide real financial advice.

All recommendations are based on simplified rule-based logic and should
NOT be used to make actual investment decisions.

Always consult with a certified financial advisor before investing.
Investment involves risk. Past performance does not guarantee future results.
```

## Contact & Support

For questions about the code:
- Review the inline comments in `app.py`
- Check the Streamlit documentation
- Test with sample scenarios

For financial advice:
- Consult your bank's investment advisor
- Speak with a certified financial planner
- Visit SEBI's official website for information

---

**Created:** July 2026
**Version:** 1.0
**Purpose:** Educational demonstration of investment advisory concepts
