# 💰 Investment Advisory AI Agent - Index

Welcome! Use this index to navigate the project.

---

## 🚀 Start Here

### First Time? Read in This Order:

1. **[QUICKSTART.md](QUICKSTART.md)** ⭐ (5 min read)
   - Installation in 3 steps
   - How to run the app
   - Quick test scenarios

2. **[README.md](README.md)** (15 min read)
   - Complete feature overview
   - How to use the app
   - Investment category explanations
   - Examples and scenarios

3. **Run the App!** 
   ```bash
   pip install streamlit pandas matplotlib numpy
   streamlit run app.py
   ```

---

## 📚 Documentation Files

### Quick Reference
| Document | Purpose | Read Time |
|----------|---------|-----------|
| [INDEX.md](INDEX.md) | You are here - Navigation guide | 2 min ⏱️ |
| [QUICKSTART.md](QUICKSTART.md) | Get started in 3 steps | 5 min ⏱️ |
| [README.md](README.md) | Complete documentation | 15 min ⏱️ |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Strategic overview | 10 min ⏱️ |

### By Use Case

**👥 For Users:**
- Start with [QUICKSTART.md](QUICKSTART.md)
- Then read [README.md](README.md)
- Try different test scenarios in the app

**💻 For Developers:**
- Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for architecture
- Read [README.md](README.md) for algorithm explanation
- Study [app.py](app.py) for implementation details
- Run [demo_scenarios.py](demo_scenarios.py) to understand logic

**🎓 For Learners:**
- Start with [README.md](README.md) for concepts
- Run demo: `python demo_scenarios.py`
- Modify [app.py](app.py) to experiment
- Check comments in code for explanations

---

## 🔧 Source Files

### Core Application
```
app.py (499 lines)
├── get_investment_allocation()    ← Main algorithm
├── get_recommendation_explanation() ← User-friendly text
├── validate_inputs()              ← Input checking
└── main()                         ← UI with Streamlit
```

### Testing & Demos
```
demo_scenarios.py (250+ lines)
├── Scenario 1: Young Professional
├── Scenario 2: Middle-Aged Employee
├── Scenario 3: Near-Retiree
├── Scenario 4: High Income High Risk
└── Scenario 5: Low Income Conservative
```

### Configuration
```
requirements.txt
├── streamlit>=1.20.0
├── pandas>=1.5.0
├── matplotlib>=3.5.0
└── numpy>=1.23.0
```

---

## 🎯 Quick Commands

### Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Or individually
pip install streamlit pandas matplotlib numpy
```

### Run Application
```bash
# Start the interactive app
streamlit run app.py

# The app will open at: http://localhost:8501
```

### Run Demo (No Streamlit needed)
```bash
# See algorithm in action with 5 test scenarios
python demo_scenarios.py
```

### Troubleshooting
```bash
# Clear Streamlit cache
streamlit cache clear

# Run on different port (if 8501 in use)
streamlit run app.py --server.port 8502

# Install specific versions if issues
pip install --upgrade -r requirements.txt
```

---

## 📊 Project Structure

```
Capstone_2507/
│
├── 📝 Documentation
│   ├── INDEX.md                  ← You are here
│   ├── QUICKSTART.md             ← Fast setup guide
│   ├── README.md                 ← Complete guide
│   └── PROJECT_SUMMARY.md        ← Strategic overview
│
├── 💻 Code
│   ├── app.py                    ← Main Streamlit app
│   ├── demo_scenarios.py         ← Standalone demo
│   └── requirements.txt          ← Dependencies
│
└── 📁 Auto-created
    └── __pycache__/              ← Python cache (ignore)
```

---

## ✨ Features at a Glance

### User Inputs
- ✅ Age (18-80)
- ✅ Monthly income
- ✅ Monthly savings
- ✅ Risk tolerance (Low/Medium/High)
- ✅ Investment goal (Short/Medium/Long-term)

### Investment Categories
- ✅ Fixed Deposit
- ✅ Recurring Deposit
- ✅ Mutual Funds
- ✅ Bonds
- ✅ Equity

### Recommendations
- ✅ Allocation percentages
- ✅ Pie chart visualization
- ✅ Monthly breakdown
- ✅ Plain-language explanations
- ✅ Key metrics & projections

### Educational Content
- ✅ How algorithm works
- ✅ Investment category details
- ✅ Example scenarios
- ✅ Risk/return explanations
- ✅ Important disclaimers

---

## 🧪 Test the App

### Test Scenario 1: Young Investor
```
Age: 27
Income: ₹60,000
Savings: ₹15,000
Risk: High
Goal: Long-term
→ Expected: High equity (~60%), low deposits
```

### Test Scenario 2: Balanced Investor
```
Age: 42
Income: ₹80,000
Savings: ₹12,000
Risk: Medium
Goal: Medium-term
→ Expected: 50-50 safety/growth split
```

### Test Scenario 3: Conservative Investor
```
Age: 60
Income: ₹50,000
Savings: ₹8,000
Risk: Low
Goal: Short-term
→ Expected: High fixed deposits (~64%), no equity
```

---

## 🎓 Algorithm Overview

### 3-Layer Decision Logic

**Layer 1: Age-based Foundation**
- Young (< 30): More equity (40%)
- Middle-aged (30-45): Moderate (25%)
- Pre-retirement (45-60): Conservative (15%)
- Post-retirement (60+): Capital preservation (10%)

**Layer 2: Risk Tolerance Adjustment**
- Low risk: +10% FD/RD, -20% Equity
- Medium risk: No change
- High risk: -5% FD/RD, +20% Equity

**Layer 3: Time Horizon Adjustment**
- Short-term: +15% safety instruments
- Medium-term: No change
- Long-term: +10% equity for growth

**Result:** Personalized allocation normalized to 100%

---

## 💡 How to Customize

### Change Colors
Edit line ~180 in `app.py`:
```python
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
```

### Adjust Risk Profiles
Edit `get_investment_allocation()` function (~line 50):
```python
elif risk_preference == 'High':
    allocation['Equity'] = base_equity + 25  # Change from +20
```

### Modify Explanations
Edit text in `get_recommendation_explanation()` (~line 180):
```python
explanation = f"""
    Your custom explanation here...
"""
```

---

## ⚠️ Important Reminders

### For Users
- ⚠️ This is **educational only** - NOT real financial advice
- ⚠️ Always consult a certified financial advisor
- ⚠️ Results are based on simplified logic
- ⚠️ Real portfolios are more complex

### For Developers
- 💡 Well-commented code for learning
- 💡 Rule-based logic (no AI/ML)
- 💡 Easily extensible architecture
- 💡 Production-ready Streamlit code

---

## 🤝 Support & Help

### Stuck?

**Issue:** App won't start
→ See [TROUBLESHOOTING](README.md#troubleshooting) in README.md

**Issue:** Don't understand algorithm
→ Read [ALGORITHM LOGIC](PROJECT_SUMMARY.md#algorithm-walkthrough) in PROJECT_SUMMARY.md

**Issue:** Want to modify something
→ See [CUSTOMIZATION](README.md#customization) in README.md

### Learn More

- **Streamlit Docs:** https://docs.streamlit.io/
- **Python Finance:** https://realpython.com/
- **Investment Basics:** https://www.sebi.gov.in/

---

## 🎯 What's Included

### Complete Package ✅
- ✅ Full-featured Streamlit app
- ✅ 499 lines of well-commented code
- ✅ 4 comprehensive documentation files
- ✅ Standalone demo script
- ✅ 5 test scenarios
- ✅ Input validation
- ✅ Error handling
- ✅ Interactive visualizations

### Total Size
- 📊 ~1,700 lines of total content
- 📝 ~550 lines of documentation
- 💻 ~750 lines of code
- ⏱️ Takes ~5-10 minutes to get running

---

## 📋 Checklist: Getting Started

- [ ] Read [QUICKSTART.md](QUICKSTART.md)
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Run app: `streamlit run app.py`
- [ ] Try the 3 test scenarios
- [ ] Read [README.md](README.md) for details
- [ ] Explore the code in `app.py`
- [ ] Run demo: `python demo_scenarios.py`
- [ ] Customize colors/logic as desired
- [ ] Share feedback!

---

## 🏁 Ready to Start?

### 1. Quickest Start (2 minutes)
```bash
pip install streamlit pandas matplotlib numpy
streamlit run app.py
```

### 2. Read First (5 minutes)
Open [QUICKSTART.md](QUICKSTART.md) to understand setup

### 3. Deep Dive (15 minutes)
Read [README.md](README.md) for full documentation

### 4. Explore Code (20 minutes)
Study `app.py` to understand implementation

---

## 📞 Navigation Tips

- **📑 All markdown files** are clickable links above
- **💻 Code files** can be opened in your editor
- **🚀 Commands** are copy-paste ready
- **🎯 Section headings** work as jump links

---

## ✅ Project Status

**Version:** 1.0  
**Status:** ✅ Complete and tested  
**Last Updated:** July 25, 2026  
**Purpose:** Educational demonstration  

**All Requirements Met:**
- ✅ User profile collection
- ✅ Investment recommendations
- ✅ Rule-based logic
- ✅ No real financial advice
- ✅ Comprehensive disclaimers
- ✅ Data visualizations
- ✅ Easy explanations
- ✅ Comments & README

---

**🎓 Happy Learning! Choose your starting point above and follow the links.** 📚
