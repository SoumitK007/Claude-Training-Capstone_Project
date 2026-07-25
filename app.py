"""
Investment Advisory AI Agent for Banking Customers
An educational demo using rule-based logic to suggest investment allocations.

DISCLAIMER: This is an educational tool only and does not provide real financial advice.
Always consult a certified financial advisor before making investment decisions.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, Tuple

# Configure the Streamlit app
st.set_page_config(
    page_title="Investment Advisory Agent",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom styling
st.markdown("""
    <style>
    .disclaimer-box {
        background-color: #FFE6E6;
        border-left: 4px solid #FF0000;
        padding: 15px;
        margin: 20px 0;
        border-radius: 4px;
    }
    .success-box {
        background-color: #E6F7E6;
        border-left: 4px solid #00AA00;
        padding: 15px;
        margin: 20px 0;
        border-radius: 4px;
    }
    .info-box {
        background-color: #E6F0FF;
        border-left: 4px solid #0066FF;
        padding: 15px;
        margin: 20px 0;
        border-radius: 4px;
    }
    .form-section {
        background-color: #F5F5F5;
        padding: 25px;
        border-radius: 10px;
        border: 2px solid #E0E0E0;
        margin: 20px 0;
    }
    .results-section {
        background-color: #FFFFFF;
        padding: 25px;
        border-radius: 10px;
        border: 2px solid #90EE90;
        margin: 20px 0;
    }
    .metric-card {
        background-color: #F0F8FF;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #1E90FF;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)


def get_investment_allocation(
    age: int,
    monthly_income: float,
    monthly_savings: float,
    risk_preference: str,
    investment_goal: str
) -> Dict[str, float]:
    """
    Calculate investment allocation using rule-based logic.

    Args:
        age: Customer's age in years
        monthly_income: Monthly income in rupees
        monthly_savings: Monthly savings in rupees
        risk_preference: One of 'Low', 'Medium', 'High'
        investment_goal: One of 'Short-term', 'Medium-term', 'Long-term'

    Returns:
        Dictionary with investment categories and percentages
    """

    allocation = {
        'Fixed Deposit': 0,
        'Recurring Deposit': 0,
        'Mutual Funds': 0,
        'Bonds': 0,
        'Equity': 0
    }

    # Base allocation based on age
    if age < 30:
        # Young investors can take more risk
        base_fd = 10
        base_rd = 10
        base_mf = 25
        base_bonds = 15
        base_equity = 40
    elif age < 45:
        # Middle-aged investors: moderate risk
        base_fd = 15
        base_rd = 15
        base_mf = 25
        base_bonds = 20
        base_equity = 25
    elif age < 60:
        # Pre-retirement: less risk
        base_fd = 20
        base_rd = 20
        base_mf = 20
        base_bonds = 25
        base_equity = 15
    else:
        # Post-retirement: capital preservation
        base_fd = 30
        base_rd = 20
        base_mf = 15
        base_bonds = 25
        base_equity = 10

    # Adjust based on risk preference
    if risk_preference == 'Low':
        # Increase fixed income, decrease equity
        allocation['Fixed Deposit'] = base_fd + 10
        allocation['Recurring Deposit'] = base_rd + 10
        allocation['Mutual Funds'] = base_mf - 5
        allocation['Bonds'] = base_bonds + 5
        allocation['Equity'] = base_equity - 20
    elif risk_preference == 'High':
        # Increase equity, decrease fixed income
        allocation['Fixed Deposit'] = max(base_fd - 5, 5)
        allocation['Recurring Deposit'] = max(base_rd - 5, 5)
        allocation['Mutual Funds'] = base_mf + 10
        allocation['Bonds'] = base_bonds - 5
        allocation['Equity'] = base_equity + 20
    else:  # Medium
        allocation['Fixed Deposit'] = base_fd
        allocation['Recurring Deposit'] = base_rd
        allocation['Mutual Funds'] = base_mf
        allocation['Bonds'] = base_bonds
        allocation['Equity'] = base_equity

    # Adjust based on investment goal
    if investment_goal == 'Short-term':
        # Prioritize liquidity and safety
        allocation['Fixed Deposit'] += 5
        allocation['Recurring Deposit'] += 5
        allocation['Bonds'] += 5
        allocation['Mutual Funds'] -= 10
        allocation['Equity'] -= 5
    elif investment_goal == 'Long-term':
        # Can take more equity risk for long-term growth
        allocation['Equity'] += 10
        allocation['Mutual Funds'] += 5
        allocation['Fixed Deposit'] -= 7
        allocation['Recurring Deposit'] -= 3
        allocation['Bonds'] -= 5
    # Medium-term uses default adjustments from risk preference

    # Ensure allocations are non-negative and sum to 100
    for key in allocation:
        allocation[key] = max(allocation[key], 0)

    total = sum(allocation.values())
    if total > 0:
        allocation = {k: (v / total) * 100 for k, v in allocation.items()}

    return allocation


def get_recommendation_explanation(
    age: int,
    risk_preference: str,
    investment_goal: str,
    monthly_savings: float,
    allocation: Dict[str, float]
) -> str:
    """
    Generate a human-friendly explanation of the recommendation.

    Args:
        age: Customer's age
        risk_preference: Risk preference level
        investment_goal: Investment time horizon
        monthly_savings: Monthly savings amount
        allocation: Investment allocation dictionary

    Returns:
        Human-friendly explanation string
    """

    explanation = f"""
    **Why this allocation for you:**

    • **Your Profile:** You are {age} years old with a {investment_goal.lower()} investment goal and {risk_preference.lower()} risk tolerance.

    • **Age Factor:** At {age}, you have approximately {max(0, 65 - age)} years until retirement, which influences how aggressive or conservative your portfolio should be.

    • **Safety First:** {allocation['Fixed Deposit']:.0f}% in Fixed Deposits and {allocation['Recurring Deposit']:.0f}% in Recurring Deposits provide guaranteed returns and capital safety.

    • **Balanced Growth:** {allocation['Mutual Funds']:.0f}% in Mutual Funds offer diversified exposure to the market with professional management.

    • **Income Generation:** {allocation['Bonds']:.0f}% in Bonds provide steady income and lower volatility.

    • **Growth Potential:** {allocation['Equity']:.0f}% in Equity gives you the chance for long-term capital appreciation.

    **Monthly Action Plan:**
    With ₹{monthly_savings:,.0f} monthly savings:
    - FD/RD: ₹{(monthly_savings * (allocation['Fixed Deposit'] + allocation['Recurring Deposit']) / 100):,.0f}/month
    - Mutual Funds: ₹{(monthly_savings * allocation['Mutual Funds'] / 100):,.0f}/month
    - Bonds: ₹{(monthly_savings * allocation['Bonds'] / 100):,.0f}/month
    - Equity: ₹{(monthly_savings * allocation['Equity'] / 100):,.0f}/month
    """

    return explanation


def validate_inputs(age: int, monthly_income: float, monthly_savings: float) -> Tuple[bool, str]:
    """
    Validate user inputs for logical consistency.

    Args:
        age: Customer's age
        monthly_income: Monthly income
        monthly_savings: Monthly savings

    Returns:
        Tuple of (is_valid, error_message)
    """

    if age < 18:
        return False, "You must be at least 18 years old to invest."

    if age > 100:
        return False, "Please enter a valid age."

    if monthly_income <= 0:
        return False, "Monthly income must be greater than 0."

    if monthly_savings <= 0:
        return False, "Monthly savings must be greater than 0."

    if monthly_savings > monthly_income:
        return False, "Monthly savings cannot exceed monthly income."

    savings_rate = (monthly_savings / monthly_income) * 100
    if savings_rate > 50:
        return False, f"Your savings rate ({savings_rate:.1f}%) seems very high. Please verify your inputs."

    return True, ""


# Main app
def main():
    st.title("💰 Investment Advisory AI Agent")
    st.subheader("Get Personalized Investment Recommendations")

    # Disclaimer section
    with st.container():
        disclaimer = """
        ⚠️ **IMPORTANT DISCLAIMER**

        This is an **educational demonstration only** and does not provide real financial advice.
        The recommendations are based on simple rule-based logic and should NOT be used to make actual investment decisions.

        Always consult with a certified financial advisor before investing.
        Past performance does not guarantee future results. All investments carry risk.
        """
        st.warning(disclaimer)

    # Create two main sections: Input Form and Results
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("### 📝 Your Financial Profile")
        st.markdown("Fill in your details below and click **Submit** to get personalized recommendations.")

        with st.form("investment_form", clear_on_submit=False):
            # Age input
            age = st.slider(
                "Your Age (years)",
                min_value=18,
                max_value=80,
                value=35,
                step=1,
                help="Your current age in years"
            )

            # Income input
            monthly_income = st.number_input(
                "Monthly Income (₹)",
                min_value=10000,
                value=50000,
                step=5000,
                help="Your gross monthly income in Indian Rupees"
            )

            # Savings input
            monthly_savings = st.number_input(
                "Monthly Savings (₹)",
                min_value=1000,
                value=10000,
                step=1000,
                help="Amount you can invest monthly from your savings"
            )

            # Risk preference
            risk_preference = st.radio(
                "Your Risk Tolerance",
                options=["Low", "Medium", "High"],
                horizontal=True,
                help="Low: Prefer safety | Medium: Balanced | High: Growth-focused"
            )

            # Investment goal
            investment_goal = st.radio(
                "Investment Time Horizon",
                options=["Short-term", "Medium-term", "Long-term"],
                horizontal=True,
                help="Short-term: < 2 years | Medium-term: 2-5 years | Long-term: > 5 years"
            )

            # Display real-time savings rate
            if monthly_income > 0:
                savings_rate = (monthly_savings / monthly_income) * 100
                st.info(f"💡 Your savings rate: **{savings_rate:.1f}%** of income")

            # Submit button
            submit_button = st.form_submit_button(
                "🎯 Get My Recommendations",
                use_container_width=True,
                type="primary"
            )

            # Handle form submission
            if submit_button:
                # Validate inputs
                is_valid, error_msg = validate_inputs(age, monthly_income, monthly_savings)

                if not is_valid:
                    st.error(f"❌ {error_msg}")
                else:
                    # Store in session state
                    st.session_state['submitted'] = True
                    st.session_state['age'] = age
                    st.session_state['monthly_income'] = monthly_income
                    st.session_state['monthly_savings'] = monthly_savings
                    st.session_state['risk_preference'] = risk_preference
                    st.session_state['investment_goal'] = investment_goal
                    st.success("✅ Form submitted! See your recommendations on the right →")

    with col2:
        st.markdown("### 📊 Your Recommendations")

        # Check if form was submitted
        if st.session_state.get('submitted'):
            # Get stored values
            age = st.session_state['age']
            monthly_income = st.session_state['monthly_income']
            monthly_savings = st.session_state['monthly_savings']
            risk_preference = st.session_state['risk_preference']
            investment_goal = st.session_state['investment_goal']

            # Calculate allocation
            allocation = get_investment_allocation(
                age, monthly_income, monthly_savings, risk_preference, investment_goal
            )

            st.markdown("---")

            # Display user profile summary
            st.markdown("**Your Profile Summary:**")
            profile_info = f"""
            - **Age:** {age} years
            - **Monthly Income:** ₹{monthly_income:,.0f}
            - **Monthly Savings:** ₹{monthly_savings:,.0f}
            - **Risk Tolerance:** {risk_preference}
            - **Investment Goal:** {investment_goal}
            """
            st.markdown(profile_info)

            st.markdown("---")

            # Allocation table
            st.markdown("**Recommended Allocation:**")
            df = pd.DataFrame({
                'Category': list(allocation.keys()),
                'Percentage': list(allocation.values()),
                'Monthly Amount': [monthly_savings * v / 100 for v in allocation.values()]
            })
            df = df.sort_values('Percentage', ascending=False)
            df = df[df['Percentage'] > 0]

            # Display as formatted table
            for idx, row in df.iterrows():
                col_pct, col_amt = st.columns([1, 1])
                with col_pct:
                    bar_width = int(row['Percentage'] / 5)
                    bar = "█" * bar_width + "░" * (20 - bar_width)
                    st.markdown(f"`{row['Category']}: {row['Percentage']:.1f}%` {bar}")
                with col_amt:
                    st.markdown(f"**₹{row['Monthly Amount']:,.0f}/month**")

            st.markdown("---")

            # Pie chart
            st.markdown("**Portfolio Visualization:**")
            fig, ax = plt.subplots(figsize=(8, 6))
            colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#FFB347']

            sorted_alloc = dict(sorted(allocation.items(), key=lambda x: x[1], reverse=True))
            sorted_alloc = {k: v for k, v in sorted_alloc.items() if v > 0}

            wedges, texts, autotexts = ax.pie(
                sorted_alloc.values(),
                labels=sorted_alloc.keys(),
                autopct='%1.1f%%',
                colors=colors[:len(sorted_alloc)],
                startangle=90,
                textprops={'fontsize': 9, 'weight': 'bold'}
            )

            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')

            ax.set_title('Your Portfolio Allocation', fontsize=12, fontweight='bold', pad=10)
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)

            st.markdown("---")

            # Key metrics
            st.markdown("**Key Metrics:**")
            metric_col1, metric_col2, metric_col3 = st.columns(3)

            with metric_col1:
                safe = allocation['Fixed Deposit'] + allocation['Recurring Deposit'] + allocation['Bonds']
                st.metric("🏦 Safety Focus", f"{safe:.1f}%", "Capital Protected")

            with metric_col2:
                growth = allocation['Mutual Funds'] + allocation['Equity']
                st.metric("📈 Growth Focus", f"{growth:.1f}%", "Long-term Returns")

            with metric_col3:
                annual = monthly_savings * 12
                st.metric("💰 Annual Savings", f"₹{annual:,.0f}/year", "Projected Investment")

            st.markdown("---")

            # Monthly breakdown
            st.markdown("**Monthly Investment Breakdown:**")
            breakdown_text = f"""
            **Total Monthly: ₹{monthly_savings:,.0f}**
            """
            st.markdown(breakdown_text)

            for category, pct in sorted(allocation.items(), key=lambda x: x[1], reverse=True):
                if pct > 0:
                    amount = monthly_savings * pct / 100
                    st.markdown(f"• **{category}:** ₹{amount:,.0f} ({pct:.1f}%)")

            st.markdown("---")

            # Explanation
            st.markdown("**Why This Allocation?**")
            explanation = get_recommendation_explanation(
                age, risk_preference, investment_goal, monthly_savings, allocation
            )
            st.markdown(explanation)

            # Annual projections
            st.markdown("---")
            st.markdown("**5 & 10 Year Projections (Simple Estimate):**")
            proj_col1, proj_col2, proj_col3 = st.columns(3)

            with proj_col1:
                st.markdown(f"**Year 1:** ₹{monthly_savings * 12:,.0f}")
            with proj_col2:
                st.markdown(f"**Year 5:** ₹{monthly_savings * 12 * 5:,.0f}")
            with proj_col3:
                st.markdown(f"**Year 10:** ₹{monthly_savings * 12 * 10:,.0f}")

            st.info("📌 Note: These are simple calculations. Actual returns depend on market performance and investment choices.")

        else:
            st.info("👈 Fill in your profile on the left and click **Get My Recommendations** to see your personalized portfolio allocation!")

    # About section - moved to bottom
    st.markdown("---")
    with st.expander("ℹ️ About This Tool & How It Works", expanded=False):
        st.header("About This Tool")

        st.markdown("""
        ### What is This?
        This Investment Advisory Agent is an **educational demonstration** that uses simple rule-based logic
        to suggest investment allocations based on your profile.

        ### How It Works
        1. **Age Factor:** Younger investors can typically take more risk
        2. **Risk Tolerance:** Adjusts portfolio between safety and growth
        3. **Time Horizon:** Short-term goals favor liquidity, long-term goals allow more equity exposure
        4. **Income & Savings:** Helps calculate realistic investment amounts

        ### Investment Categories Explained

        **Fixed Deposit (FD)**
        - Guaranteed returns (typically 6-7% annually)
        - Very safe, capital protected
        - Best for: Emergency funds, short-term needs

        **Recurring Deposit (RD)**
        - Regular deposits with fixed returns
        - Safe and disciplined saving method
        - Best for: Building habits, small regular investments

        **Mutual Funds**
        - Professionally managed portfolios
        - Market-linked returns, more diverse than individual stocks
        - Best for: Hands-off investors, moderate to long-term goals

        **Bonds**
        - Fixed income securities with periodic interest
        - Lower risk than stocks, higher returns than FDs
        - Best for: Income generation, moderate safety

        **Equity**
        - Direct or indirect stock market investment
        - Highest growth potential, higher volatility
        - Best for: Long-term investors, those comfortable with risk

        ### Algorithm: 3-Layer Decision Logic

        **Layer 1: Age Foundation**
        - Age < 30: Base 40% equity, 10% FD
        - Age 30-45: Base 25% equity, 15% FD
        - Age 45-60: Base 15% equity, 20% FD
        - Age 60+: Base 10% equity, 30% FD

        **Layer 2: Risk Adjustment**
        - Low: -20% equity, +10% FD
        - Medium: No change
        - High: +20% equity, -5% FD

        **Layer 3: Goal Adjustment**
        - Short-term: +15% safety (FD/Bonds)
        - Medium-term: No change
        - Long-term: +10% equity, +5% growth

        ### Important Disclaimers

        ⚠️ **This tool does NOT provide real financial advice.**

        - Results are based on simplified rule-based logic
        - Real portfolio allocation depends on many more factors
        - Tax implications are not considered
        - Market conditions and personal circumstances vary
        - Always consult a certified financial advisor

        ### Next Steps
        1. Use this as an educational framework
        2. Discuss recommendations with a certified financial advisor
        3. Review actual investment products from your bank
        4. Start with what you're comfortable with
        """)

        st.info("💡 **Tip:** Different financial goals may need different allocations. Regularly review and rebalance your portfolio.")


if __name__ == "__main__":
    # Initialize session state
    if 'age' not in st.session_state:
        st.session_state['age'] = None

    main()
