"""
Demo scenarios showing how the Investment Advisory Agent works.
Run: python demo_scenarios.py

This script demonstrates the recommendation engine without Streamlit or matplotlib.
Useful for understanding the algorithm and testing new logic.
"""


def get_investment_allocation(age, monthly_income, monthly_savings, risk_preference, investment_goal):
    """
    Calculate investment allocation using rule-based logic.
    Standalone version without Streamlit dependencies.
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
        base_fd = 10
        base_rd = 10
        base_mf = 25
        base_bonds = 15
        base_equity = 40
    elif age < 45:
        base_fd = 15
        base_rd = 15
        base_mf = 25
        base_bonds = 20
        base_equity = 25
    elif age < 60:
        base_fd = 20
        base_rd = 20
        base_mf = 20
        base_bonds = 25
        base_equity = 15
    else:
        base_fd = 30
        base_rd = 20
        base_mf = 15
        base_bonds = 25
        base_equity = 10

    # Adjust based on risk preference
    if risk_preference == 'Low':
        allocation['Fixed Deposit'] = base_fd + 10
        allocation['Recurring Deposit'] = base_rd + 10
        allocation['Mutual Funds'] = base_mf - 5
        allocation['Bonds'] = base_bonds + 5
        allocation['Equity'] = base_equity - 20
    elif risk_preference == 'High':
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
        allocation['Fixed Deposit'] += 5
        allocation['Recurring Deposit'] += 5
        allocation['Bonds'] += 5
        allocation['Mutual Funds'] -= 10
        allocation['Equity'] -= 5
    elif investment_goal == 'Long-term':
        allocation['Equity'] += 10
        allocation['Mutual Funds'] += 5
        allocation['Fixed Deposit'] -= 7
        allocation['Recurring Deposit'] -= 3
        allocation['Bonds'] -= 5

    # Normalize
    for key in allocation:
        allocation[key] = max(allocation[key], 0)

    total = sum(allocation.values())
    if total > 0:
        allocation = {k: (v / total) * 100 for k, v in allocation.items()}

    return allocation


def validate_inputs(age, monthly_income, monthly_savings):
    """Validate user inputs."""

    if age < 18 or age > 100:
        return False, "Invalid age"
    if monthly_income <= 0:
        return False, "Income must be positive"
    if monthly_savings <= 0:
        return False, "Savings must be positive"
    if monthly_savings > monthly_income:
        return False, "Savings exceed income"

    return True, ""


def print_scenario(scenario_name, age, income, savings, risk, goal):
    """Print a detailed breakdown of one scenario."""

    print("\n" + "=" * 70)
    print(f"📊 {scenario_name}")
    print("=" * 70)

    # Validate
    is_valid, error = validate_inputs(age, income, savings)
    if not is_valid:
        print(f"❌ Error: {error}")
        return

    # Get allocation
    allocation = get_investment_allocation(age, income, savings, risk, goal)

    # Print profile
    print(f"\n👤 PROFILE:")
    print(f"   Age: {age} years")
    print(f"   Monthly Income: ₹{income:,}")
    print(f"   Monthly Savings: ₹{savings:,}")
    print(f"   Savings Rate: {(savings/income)*100:.1f}%")
    print(f"   Risk Tolerance: {risk}")
    print(f"   Investment Goal: {goal}")

    # Print allocation
    print(f"\n💼 RECOMMENDED ALLOCATION:")
    for category, percentage in sorted(allocation.items(), key=lambda x: x[1], reverse=True):
        monthly_amount = savings * percentage / 100
        bar_length = int(percentage / 5)
        bar = "█" * bar_length + "░" * (20 - bar_length)
        print(f"   {category:20} {percentage:6.1f}% [{bar}] ₹{monthly_amount:>8,.0f}/mo")

    total_percentage = sum(allocation.values())
    print(f"   {'TOTAL':20} {total_percentage:6.1f}%")

    # Monthly breakdown
    print(f"\n📅 MONTHLY INVESTMENT BREAKDOWN:")
    print(f"   Total Monthly Savings: ₹{savings:,}")
    fd_amount = savings * allocation['Fixed Deposit'] / 100
    rd_amount = savings * allocation['Recurring Deposit'] / 100
    mf_amount = savings * allocation['Mutual Funds'] / 100
    bonds_amount = savings * allocation['Bonds'] / 100
    equity_amount = savings * allocation['Equity'] / 100

    if fd_amount > 0:
        print(f"   → Fixed Deposit:       ₹{fd_amount:>8,.0f}/mo ({allocation['Fixed Deposit']:.1f}%)")
    if rd_amount > 0:
        print(f"   → Recurring Deposit:   ₹{rd_amount:>8,.0f}/mo ({allocation['Recurring Deposit']:.1f}%)")
    if mf_amount > 0:
        print(f"   → Mutual Funds:        ₹{mf_amount:>8,.0f}/mo ({allocation['Mutual Funds']:.1f}%)")
    if bonds_amount > 0:
        print(f"   → Bonds:               ₹{bonds_amount:>8,.0f}/mo ({allocation['Bonds']:.1f}%)")
    if equity_amount > 0:
        print(f"   → Equity:              ₹{equity_amount:>8,.0f}/mo ({allocation['Equity']:.1f}%)")

    # Annual projection
    print(f"\n📈 ANNUAL PROJECTION (Year 1):")
    annual_savings = savings * 12
    print(f"   Total Annual Savings: ₹{annual_savings:,}")
    print(f"   5-Year Savings: ₹{annual_savings * 5:,}")
    print(f"   10-Year Savings: ₹{annual_savings * 10:,}")

    # Key metrics
    print(f"\n📌 KEY METRICS:")
    safe_pct = allocation['Fixed Deposit'] + allocation['Recurring Deposit'] + allocation['Bonds']
    growth_pct = allocation['Mutual Funds'] + allocation['Equity']
    print(f"   Safety-focused: {safe_pct:.1f}% (Capital preserved)")
    print(f"   Growth-focused: {growth_pct:.1f}% (Long-term returns)")

    # Simple projection
    print(f"\n💰 SIMPLE 10-YEAR PROJECTION (Conservative Estimates):")
    fd_return = 0.065  # 6.5% for FD
    rd_return = 0.065  # 6.5% for RD
    mf_return = 0.10   # 10% for MF
    bonds_return = 0.06  # 6% for bonds
    equity_return = 0.12  # 12% for equity (conservative)

    total_invested = annual_savings * 10
    estimated_returns = 0
    estimated_returns += fd_amount * 12 * fd_return * 5.5
    estimated_returns += rd_amount * 12 * rd_return * 5.5
    estimated_returns += mf_amount * 12 * mf_return * 5.5
    estimated_returns += bonds_amount * 12 * bonds_return * 5.5
    estimated_returns += equity_amount * 12 * equity_return * 5.5

    print(f"   Total Invested: ₹{total_invested:,}")
    print(f"   Estimated Returns: ₹{estimated_returns:,.0f}")
    print(f"   ⚠️  Rough estimate - consult a financial advisor for accurate projections")


def main():
    """Run all demo scenarios."""

    print("\n" + "🎓 INVESTMENT ADVISORY AI - DEMO SCENARIOS".center(70))
    print("Educational demonstration of investment allocation logic".center(70))
    print("⚠️  NOT real financial advice - consult a certified advisor".center(70))

    # Scenario 1: Young Professional
    print_scenario(
        "Scenario 1: Young Professional (Tech Worker)",
        age=27,
        income=60000,
        savings=15000,
        risk="High",
        goal="Long-term"
    )

    # Scenario 2: Middle-Aged Employee
    print_scenario(
        "Scenario 2: Middle-Aged Employee (Balanced)",
        age=42,
        income=80000,
        savings=12000,
        risk="Medium",
        goal="Medium-term"
    )

    # Scenario 3: Near-Retiree
    print_scenario(
        "Scenario 3: Near-Retiree (Conservative)",
        age=58,
        income=50000,
        savings=8000,
        risk="Low",
        goal="Short-term"
    )

    # Scenario 4: High Income, High Risk
    print_scenario(
        "Scenario 4: High Income High Risk (Entrepreneur)",
        age=35,
        income=200000,
        savings=50000,
        risk="High",
        goal="Long-term"
    )

    # Scenario 5: Low Income, Conservative
    print_scenario(
        "Scenario 5: Low Income Conservative (Starting Out)",
        age=23,
        income=25000,
        savings=5000,
        risk="Low",
        goal="Medium-term"
    )

    # Summary comparison
    print("\n" + "=" * 70)
    print("📊 SCENARIO COMPARISON")
    print("=" * 70)

    scenarios = [
        ("Young Professional", 27, 60000, 15000, "High", "Long-term"),
        ("Middle-Aged", 42, 80000, 12000, "Medium", "Medium-term"),
        ("Near-Retiree", 58, 50000, 8000, "Low", "Short-term"),
    ]

    print("\n{:<18} {:<8} {:<10} {:<10}".format("Scenario", "Equity%", "FD+RD%", "Bonds%"))
    print("-" * 50)

    for name, age, income, savings, risk, goal in scenarios:
        alloc = get_investment_allocation(age, income, savings, risk, goal)
        equity = alloc['Equity']
        safe = alloc['Fixed Deposit'] + alloc['Recurring Deposit']
        bonds = alloc['Bonds']
        print("{:<18} {:<8.1f} {:<10.1f} {:<10.1f}".format(name, equity, safe, bonds))

    print("\n" + "=" * 70)
    print("\n✅ Key Observations:")
    print("   • Younger investors → Higher equity allocation")
    print("   • Older investors → Higher fixed deposits")
    print("   • High risk → More equity, less fixed deposits")
    print("   • Short-term goals → More liquidity (FD/RD)")
    print("\n⚠️  Remember: This is educational only!")
    print("   Always consult a certified financial advisor.\n")


if __name__ == "__main__":
    main()
