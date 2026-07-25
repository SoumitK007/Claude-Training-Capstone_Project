# Investment Calculator Skill

**Trigger:** When user asks for investment calculations

```yaml
---
name: investment-calculator
description: Calculate investment allocations based on user profile
icon: 💰
category: investment
keywords:
  - calculate
  - allocation
  - investment
  - portfolio
  - recommend
---
```

## When to Invoke

- User provides age, income, savings, risk level, and goal
- User asks "What should I invest in?"
- User requests portfolio allocation
- User wants to understand investment breakdown
- User needs monthly investment guidance

## Input Parameters

```json
{
  "age": 28,
  "monthly_income": 60000,
  "monthly_savings": 15000,
  "risk_preference": "High",
  "investment_goal": "Long-term"
}
```

## Output Format

```json
{
  "profile": {
    "age": 28,
    "savings_rate": 25.0,
    "profile_type": "young-aggressive"
  },
  "allocation": {
    "Fixed Deposit": 0.0,
    "Recurring Deposit": 1.7,
    "Mutual Funds": 34.2,
    "Bonds": 4.3,
    "Equity": 59.8
  },
  "monthly_breakdown": {
    "Fixed Deposit": 0,
    "Recurring Deposit": 256,
    "Mutual Funds": 5128,
    "Bonds": 641,
    "Equity": 8974
  },
  "metrics": {
    "safety_focus": 6.0,
    "growth_focus": 94.0,
    "annual_savings": 180000
  },
  "explanation": "Personalized explanation text..."
}
```

## Validation Rules

- Age: 18-80
- Income: > ₹10,000
- Savings: > ₹1,000 and ≤ Income
- Risk: Low/Medium/High
- Goal: Short/Medium/Long-term

## Error Handling

Return error if:
- Age < 18 or > 80
- Savings > Income
- Invalid risk/goal values
- Missing required fields

## Performance SLA

- Response time: < 500ms
- Success rate: > 99%
- Availability: 24/7
