# 🚀 Quick Start Guide

## Installation & Running in 3 Steps

### Step 1: Install Dependencies
```bash
pip install streamlit pandas matplotlib numpy
```

### Step 2: Run the App
```bash
streamlit run app.py
```

### Step 3: Open in Browser
The app will automatically open at `http://localhost:8501`

---

## Testing the App

### Test Scenario 1: Young Investor
1. Age: **27**
2. Monthly Income: **₹60,000**
3. Monthly Savings: **₹12,000**
4. Risk Tolerance: **High**
5. Investment Goal: **Long-term**

**Expected Result:** High equity allocation (~45%), lower fixed deposits (~5%)

### Test Scenario 2: Balanced Investor
1. Age: **40**
2. Monthly Income: **₹75,000**
3. Monthly Savings: **₹10,000**
4. Risk Tolerance: **Medium**
5. Investment Goal: **Medium-term**

**Expected Result:** Balanced allocation across all categories

### Test Scenario 3: Conservative Investor
1. Age: **60**
2. Monthly Income: **₹50,000**
3. Monthly Savings: **₹8,000**
4. Risk Tolerance: **Low**
5. Investment Goal: **Short-term**

**Expected Result:** High fixed deposits (~30%), low equity (~10%)

---

## Features to Try

✅ **Profile Tab**
- Adjust sliders to see how age affects recommendations
- Change risk preference to see portfolio shift
- Modify investment goal to see time-horizon effects

✅ **Recommendations Tab**
- View allocation pie chart
- See monthly investment breakdown
- Read personalized explanation
- Check key metrics

✅ **About Tab**
- Learn what each investment category means
- Understand how the algorithm works
- Review important disclaimers

---

## Customization Ideas

### 1. Change Color Scheme
Edit line ~180 in `app.py`:
```python
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
```

Try different colors:
- Professional: `['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']`
- Pastel: `['#FFB3BA', '#FFFFBA', '#BAE1FF', '#BAC4FF', '#E0BBE4']`

### 2. Adjust Risk Profiles
Edit the `get_investment_allocation()` function (around line 50):
```python
# Currently: High risk adds 20% to equity
# Change to: allocation['Equity'] = base_equity + 25
```

### 3. Add New Investment Categories
1. Add to allocation dict: `'Cryptocurrency': 0`
2. Add percentage logic in the function
3. Add color to the colors list
4. Update explanations

---

## Common Issues & Solutions

**Issue:** `streamlit: command not found`
```bash
# Solution: Install streamlit
pip install streamlit
```

**Issue:** `ModuleNotFoundError: No module named 'pandas'`
```bash
# Solution: Install all dependencies
pip install -r requirements.txt
```

**Issue:** Port 8501 already in use
```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

**Issue:** App is slow
```bash
# Solution: Clear cache
streamlit cache clear
streamlit run app.py
```

---

## Project Structure

```
Capstone_2507/
├── app.py              ← Main app (well-commented)
├── requirements.txt    ← Dependencies
├── README.md          ← Full documentation
└── QUICKSTART.md      ← This file
```

## Next Steps

1. **Run the app** and explore different profiles
2. **Try all 3 test scenarios** to see different allocations
3. **Read the README.md** for detailed explanations
4. **Customize colors/logic** to match your preferences
5. **Share with others** for feedback

---

## Key Takeaways

This app demonstrates:
- ✅ How investment allocation works
- ✅ Why age and risk matter
- ✅ How to build Streamlit applications
- ✅ Rule-based recommendation logic

Remember:
- ⚠️ This is **educational only**
- ⚠️ Not real financial advice
- ⚠️ Always consult a financial advisor
- ✅ Use as learning tool or starting point

---

**Happy Learning! 🎓**
