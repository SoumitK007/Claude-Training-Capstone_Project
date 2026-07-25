"""
Investment Advisory AI Agent for Banking Customers
====================================================

This is an educational demonstration of an investment advisory system.
It uses simple rule-based logic to suggest investment allocations based on user inputs.

DISCLAIMER: This is an educational demo only and does not provide real financial advice.
Always consult with a qualified financial advisor before making investment decisions.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Investment Advisory Agent",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .disclaimer {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 15px;
        border-radius: 4px;
        margin: 20px 0;
    }
    .recommendation-box {
        background-color: #e7f3ff;
        border-left: 4px solid #2196F3;
        padding: 15px;
        border-radius: 4px;
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)


# ============================================================================
# INVESTMENT ALLOCATION RULES
# ============================================================================
def calculate_allocation(age, monthly_income, monthly_savings, risk_preference, 
                        investment_goal):
    """
    Calculate recommended investment allocation using rule-based logic.
    
    Parameters:
    -----------
    age : int
        Age of the customer
    monthly_income : float
        Monthly income of the customer
    monthly_savings : float
        Amount the customer can save monthly
    risk_preference : str
        Risk preference: 'Low', 'Medium', 'High'
    investment_goal : str
        Investment goal: 'Short-term', 'Medium-term', 'Long-term'
    
    Returns:
    --------
    dict : Dictionary containing recommended allocations for each investment category
    """
    
    # Initialize allocation percentages
    allocation = {
        "Fixed Deposit": 0,
        "Recurring Deposit": 0,
        "Bonds": 0,
        "Mutual Funds": 0,
        "Equity": 0
    }
    
    # RULE 1: Base allocation by risk preference
    # ============================================
    if risk_preference == "Low":
        allocation["Fixed Deposit"] = 40
        allocation["Recurring Deposit"] = 20
        allocation["Bonds"] = 25
        allocation["Mutual Funds"] = 10
        allocation["Equity"] = 5
    
    elif risk_preference == "Medium":
        allocation["Fixed Deposit"] = 20
        allocation["Recurring Deposit"] = 15
        allocation["Bonds"] = 20
        allocation["Mutual Funds"] = 30
        allocation["Equity"] = 15
    
    elif risk_preference == "High":
        allocation["Fixed Deposit"] = 5
        allocation["Recurring Deposit"] = 5
        allocation["Bonds"] = 10
        allocation["Mutual Funds"] = 35
        allocation["Equity"] = 45
    
    # RULE 2: Adjust based on age (younger people can take more risk)
    # ================================================================
    if age < 30:
        allocation["Fixed Deposit"] = max(0, allocation["Fixed Deposit"] - 5)
        allocation["Equity"] = min(100, allocation["Equity"] + 5)
    elif age > 50:
        allocation["Equity"] = max(0, allocation["Equity"] - 10)
        allocation["Fixed Deposit"] = min(100, allocation["Fixed Deposit"] + 10)
    
    # RULE 3: Adjust based on investment goal
    # ========================================
    if investment_goal == "Short-term":
        allocation["Fixed Deposit"] = allocation["Fixed Deposit"] + 10
        allocation["Equity"] = max(0, allocation["Equity"] - 10)
        allocation["Bonds"] = allocation["Bonds"] + 5
    
    elif investment_goal == "Long-term":
        allocation["Equity"] = min(100, allocation["Equity"] + 15)
        allocation["Fixed Deposit"] = max(0, allocation["Fixed Deposit"] - 10)
        allocation["Recurring Deposit"] = max(0, allocation["Recurring Deposit"] - 5)
    
    # Normalize to ensure total is 100%
    total = sum(allocation.values())
    if total > 0:
        allocation = {k: (v / total) * 100 for k, v in allocation.items()}
    
    return allocation


# ============================================================================
# INVESTMENT RECOMMENDATIONS
# ============================================================================
def get_recommendation_details(allocation, investment_goal, risk_preference):
    """
    Generate detailed recommendations for each investment category.
    
    Parameters:
    -----------
    allocation : dict
        Dictionary with allocation percentages
    investment_goal : str
        Investment goal
    risk_preference : str
        Risk preference level
    
    Returns:
    --------
    dict : Detailed recommendations for each category
    """
    
    details = {}
    
    # Fixed Deposit recommendations
    details["Fixed Deposit"] = {
        "description": "Safe, guaranteed returns with government insurance.",
        "benefits": [
            "✓ 100% safe with insurance coverage up to ₹5 lakhs",
            "✓ Fixed, guaranteed interest rate",
            "✓ No market risk"
        ],
        "consideration": "Lower returns compared to market-linked investments."
    }
    
    # Recurring Deposit recommendations
    details["Recurring Deposit"] = {
        "description": "Regular small investments with guaranteed returns.",
        "benefits": [
            "✓ Disciplined savings approach",
            "✓ Good for building savings habit",
            "✓ Flexible tenure options"
        ],
        "consideration": "Returns lower than mutual funds and equity."
    }
    
    # Bonds recommendations
    details["Bonds"] = {
        "description": "Government/Corporate bonds with periodic interest.",
        "benefits": [
            "✓ Regular income through interest",
            "✓ Lower risk than equity",
            "✓ Tax-saving options available (e.g., NSC)"
        ],
        "consideration": "Limited liquidity and return depends on bond type."
    }
    
    # Mutual Funds recommendations
    details["Mutual Funds"] = {
        "description": "Professionally managed portfolios with diversification.",
        "benefits": [
            "✓ Expert fund management",
            "✓ Diversification reduces risk",
            "✓ Better long-term growth potential"
        ],
        "consideration": "May have market volatility and recurring charges (expense ratio)."
    }
    
    # Equity recommendations
    details["Equity"] = {
        "description": "Stock market investments with high growth potential.",
        "benefits": [
            "✓ Highest long-term growth potential",
            "✓ Dividend income possible",
            "✓ Tax benefits in India (LTCG)"
        ],
        "consideration": "Higher risk, short-term volatility, requires patience and research."
    }
    
    return details


# ============================================================================
# STREAMLIT APP MAIN INTERFACE
# ============================================================================

# Title and Header
st.title("💰 Investment Advisory AI Agent")
st.subheader("Educational Investment Recommendation System for Banking Customers")

# Disclaimer Section
st.markdown("""
<div class="disclaimer">
    <strong>⚠️ IMPORTANT DISCLAIMER:</strong><br>
    This is an educational demonstration only and does NOT provide real financial advice.
    The recommendations are based on simplified rule-based logic and should not be used for actual investment decisions.
    Please consult with a qualified financial advisor before making any investment choices.
</div>
""", unsafe_allow_html=True)

# Main Application
st.markdown("---")

# Create two columns for better layout
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📋 Your Information")
    
    # Input Section
    age = st.number_input(
        "What is your age?",
        min_value=18,
        max_value=100,
        value=35,
        step=1,
        help="Your age helps us understand your investment timeline."
    )
    
    monthly_income = st.number_input(
        "What is your monthly income? (₹)",
        min_value=0,
        max_value=1000000,
        value=50000,
        step=5000,
        help="Enter your average monthly income in Rupees."
    )
    
    monthly_savings = st.number_input(
        "How much can you save monthly? (₹)",
        min_value=0,
        max_value=500000,
        value=10000,
        step=1000,
        help="Enter the amount you can invest every month."
    )
    
    # Validate savings doesn't exceed income
    if monthly_savings > monthly_income:
        st.warning("⚠️ Monthly savings cannot exceed monthly income!")
        monthly_savings = monthly_income
    
    risk_preference = st.radio(
        "What is your risk preference?",
        ("Low", "Medium", "High"),
        help="""
        - **Low**: Prefer safety and stable returns
        - **Medium**: Balance between safety and growth
        - **High**: Want maximum growth, can handle volatility
        """
    )
    
    investment_goal = st.radio(
        "What is your investment goal?",
        ("Short-term", "Medium-term", "Long-term"),
        help="""
        - **Short-term**: 1-3 years
        - **Medium-term**: 3-7 years
        - **Long-term**: 7+ years
        """
    )
    
    # Get Recommendation Button
    st.markdown("---")
    get_recommendation = st.button(
        "📊 Get My Recommendation",
        type="primary",
        use_container_width=True
    )

# Results Section
if get_recommendation:
    with col2:
        # Calculate allocation
        allocation = calculate_allocation(
            age, monthly_income, monthly_savings,
            risk_preference, investment_goal
        )
        
        # Display recommendation summary
        st.subheader("🎯 Your Recommended Allocation")
        
        # Create pie chart
        fig, ax = plt.subplots(figsize=(10, 8))
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
        
        # Filter out zero allocations for cleaner chart
        allocations_display = {k: v for k, v in allocation.items() if v > 0}
        
        wedges, texts, autotexts = ax.pie(
            allocations_display.values(),
            labels=allocations_display.keys(),
            autopct='%1.1f%%',
            colors=colors[:len(allocations_display)],
            startangle=90,
            textprops={'fontsize': 11, 'weight': 'bold'}
        )
        
        # Enhance text readability
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title("Recommended Investment Allocation", fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        
        st.pyplot(fig)
        
        # Display allocation percentages
        st.markdown("#### Allocation Breakdown:")
        allocation_df = pd.DataFrame({
            "Investment Category": allocation.keys(),
            "Recommended %": [f"{v:.1f}%" for v in allocation.values()]
        })
        st.dataframe(allocation_df, use_container_width=True, hide_index=True)
        
        # Calculate monthly investment amounts
        st.markdown("#### Monthly Investment Suggestion (based on your ₹{:,.0f} monthly savings):".format(monthly_savings))
        
        monthly_amounts = {k: (v / 100) * monthly_savings for k, v in allocation.items()}
        amounts_df = pd.DataFrame({
            "Investment Category": monthly_amounts.keys(),
            "Monthly Amount (₹)": [f"₹{v:,.2f}" for v in monthly_amounts.values()]
        })
        st.dataframe(amounts_df, use_container_width=True, hide_index=True)
        
        # Summary stats
        annual_savings = monthly_savings * 12
        st.info(f"""
        📈 **Summary:**
        - Annual Investment Capacity: ₹{annual_savings:,.0f}
        - Profile: {age} years old, {risk_preference} risk preference, {investment_goal} goal
        - Savings Rate: {(monthly_savings/monthly_income)*100:.1f}% of income
        """)

# Detailed Recommendations Section
st.markdown("---")

if get_recommendation:
    st.subheader("📚 Detailed Investment Recommendations")
    
    details = get_recommendation_details(allocation, investment_goal, risk_preference)
    
    # Create tabs for each investment category
    tabs = st.tabs(list(details.keys()))
    
    for tab, category in zip(tabs, details.keys()):
        with tab:
            detail = details[category]
            allocated_amount = monthly_amounts[category]
            
            # Show allocation for this category
            st.write(f"**Recommended Allocation:** {allocation[category]:.1f}%")
            st.write(f"**Suggested Monthly Investment:** ₹{allocated_amount:,.2f}")
            
            st.markdown("---")
            
            st.write(f"**What is {category}?**")
            st.write(detail["description"])
            
            st.write(f"\n**Benefits:**")
            for benefit in detail["benefits"]:
                st.write(benefit)
            
            st.write(f"\n**Important Consideration:**")
            st.warning(detail["consideration"])
    
    # Additional Tips Section
    st.markdown("---")
    st.subheader("💡 General Investment Tips")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **✓ Do's:**
        - Start with what you can afford
        - Invest regularly (SIP/recurring deposits)
        - Keep emergency fund separate
        - Review portfolio annually
        - Learn before investing
        - Stay disciplined
        """)
    
    with col2:
        st.markdown("""
        **✗ Don'ts:**
        - Don't invest borrowed money
        - Don't panic during market downturns
        - Don't follow herd mentality
        - Don't neglect emergency reserves
        - Don't put all eggs in one basket
        - Don't ignore fees and charges
        """)

# Educational Information Section
st.markdown("---")
st.subheader("📖 Understanding Investment Categories")

education = {
    "Fixed Deposit (FD)": {
        "interest_rate": "6-8% p.a. (varies by bank)",
        "risk": "Very Low",
        "liquidity": "Predetermined term",
        "tenure": "3 months to 10 years",
        "who_should": "Risk-averse investors, retirees, emergency fund"
    },
    "Recurring Deposit (RD)": {
        "interest_rate": "5-7% p.a.",
        "risk": "Very Low",
        "liquidity": "Predetermined term",
        "tenure": "3 months to 10 years",
        "who_should": "Disciplined savers, regular income earners"
    },
    "Bonds": {
        "interest_rate": "5-9% p.a. (varies by type)",
        "risk": "Low to Medium",
        "liquidity": "Good liquidity before maturity",
        "tenure": "2-40 years",
        "who_should": "Income-seeking investors, tax planning"
    },
    "Mutual Funds": {
        "interest_rate": "10-15% p.a. (historic avg)",
        "risk": "Medium",
        "liquidity": "Daily redemption",
        "tenure": "Flexible",
        "who_should": "Balanced investors, long-term growth"
    },
    "Equity": {
        "interest_rate": "12-18% p.a. (historic avg)",
        "risk": "High",
        "liquidity": "Daily (depends on holdings)",
        "tenure": "Flexible",
        "who_should": "Risk-tolerant investors, long-term goals"
    }
}

for category, info in education.items():
    with st.expander(f"📌 {category}"):
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Expected Return:** {info['interest_rate']}")
            st.write(f"**Risk Level:** {info['risk']}")
        with col2:
            st.write(f"**Liquidity:** {info['liquidity']}")
            st.write(f"**Tenure:** {info['tenure']}")
        st.write(f"\n**Suitable for:** {info['who_should']}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 12px;">
    <p>Investment Advisory AI Agent v1.0 | Educational Demo Only</p>
    <p>Created on: 2024 | For Banking Customers</p>
    <p>⚠️ This tool is for learning purposes only. Always consult a certified financial advisor.</p>
</div>
""", unsafe_allow_html=True)
