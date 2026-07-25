# Enterprise Framework Implementation Guide

## Overview

This guide provides a complete walkthrough of implementing Skills, Subagents, Hooks, MCP Integration, Governance, and Observability frameworks for the Investment Advisory AI Agent.

---

## Quick Start

### 1. Initialize Framework

```python
from framework_implementation import InvestmentAdvisoryFramework

# Create and initialize
framework = InvestmentAdvisoryFramework()
framework.initialize()

# Check status
print(framework.get_framework_status())
```

### 2. Process a Request

```python
import asyncio

async def process_request():
    user_data = {
        "age": 28,
        "monthly_income": 60000,
        "monthly_savings": 15000,
        "risk_preference": "High",
        "investment_goal": "Long-term"
    }
    
    result = await framework.process_investment_request(
        user_data,
        user_id="user_123",
        trace_id="trace_xyz"
    )
    
    print(result)

asyncio.run(process_request())
```

---

## Component Deep Dive

### Skills Framework

#### Creating a Custom Skill

```python
from framework_implementation import Skill, SkillInput, SkillOutput

class CustomAnalyzerSkill(Skill):
    def __init__(self):
        super().__init__(id="custom-analyzer", name="Custom Analyzer")
    
    async def execute(self, input_data: SkillInput) -> SkillOutput:
        # Your implementation
        pass

# Register
framework.register_skill(CustomAnalyzerSkill())
```

#### Invoking a Skill

```python
# Get skill
skill = framework.skills["investment-calculator"]

# Create input
input_data = SkillInput(
    age=28,
    monthly_income=60000,
    monthly_savings=15000,
    risk_preference="High",
    investment_goal="Long-term"
)

# Execute
output = await skill.execute(input_data)

# Use output
print(output.allocation)
print(output.monthly_breakdown)
print(output.metrics)
```

### Subagents Framework

#### Registering an Agent

```python
from framework_implementation import Subagent, AgentConfig, AgentType

config = AgentConfig(
    id="investment-advisor",
    name="Investment Advisor",
    agent_type=AgentType.INVESTMENT_ADVISOR,
    model="claude-opus-5",
    reasoning_effort="high",
    tools=["investment-calculator"],
    permissions=["read:user_profile", "write:recommendations"],
    sla_response_time_ms=2000
)

agent = Subagent(config)
framework.agent_orchestrator.register_agent(agent)
```

#### Executing Agents

```python
# Sequential execution
results = await framework.agent_orchestrator.execute_agents(
    agent_ids=["investment-advisor", "risk-analyst"],
    input_data=user_data
)

# Parallel execution (default)
framework.agent_orchestrator.parallel_execution = True
results = await framework.agent_orchestrator.execute_agents(...)
```

### Hooks Framework

#### Registering a Hook

```python
from framework_implementation import Hook, HookRegistry, HookType

async def on_form_submit(context):
    """Handle form submission"""
    print(f"Form submitted: {context}")

hook = Hook(
    id="form-submit",
    name="Form Submit Handler",
    event="form_submit",
    hook_type=HookType.AFTER_ACTION,
    handler=on_form_submit,
    priority=10,
    enabled=True
)

framework.hook_registry.register_hook(hook)
```

#### Triggering Hooks

```python
# Trigger all hooks for an event
await framework.hook_registry.trigger_hooks(
    "form_submit",
    {"user_id": "user_123", "data": {...}}
)
```

### Governance Framework

#### Validating Against Policies

```python
# Validate allocation
is_compliant, violations = framework.policy_validator.validate(
    allocation={"Equity": 60, "Bonds": 20, "Fixed Deposit": 20},
    profile={"age": 28, "risk_preference": "High"}
)

if is_compliant:
    print("Allocation is compliant!")
else:
    print(f"Violations: {violations}")
```

#### Custom Policy Rules

```python
from framework_implementation import Policy

policy = Policy(
    id="custom-policy",
    name="Custom Policy",
    version="1.0.0",
    enabled=True,
    priority="high",
    rules=[
        {
            "id": "max-equity-rule",
            "description": "Max equity by age",
            "condition": "equity_pct <= max_equity_for_age"
        }
    ]
)

framework.policy_validator.register_policy(policy)
```

### Observability Framework

#### Recording Metrics

```python
# Record a metric
framework.metrics_collector.record_metric(
    metric_name="recommendations_generated",
    metric_type="counter",
    value=1,
    labels={"profile_type": "young-aggressive"}
)

# Record latency
framework.metrics_collector.record_metric(
    metric_name="calculation_time_ms",
    metric_type="histogram",
    value=234.5,
    labels={"calculator": "investment"}
)
```

#### Audit Logging

```python
# Log action to audit trail
framework.audit_trail.log_action(
    trace_id="trace_xyz",
    user_id="user_123",
    event_type="recommendation_generated",
    resource="allocation",
    action="create",
    status="success",
    details={"age": 28, "risk": "High"}
)

# Retrieve audit history
history = framework.audit_trail.get_audit_history(trace_id="trace_xyz")
print(history)
```

---

## Configuration Files

### skills.json

Location: `.claude/skills.json`

```json
{
  "skills": [
    {
      "id": "investment-calculator",
      "name": "Investment Calculator",
      "enabled": true,
      "permissions": ["read:user_profile", "execute:calculations"]
    }
  ]
}
```

### agents.json

Location: `.claude/agents/agents.json`

```json
{
  "agents": [
    {
      "id": "investment-advisor",
      "name": "Investment Advisor",
      "model": "claude-opus-5",
      "tools": ["investment-calculator"]
    }
  ]
}
```

### hooks.json

Location: `.claude/hooks/hooks.json`

```json
{
  "hooks": {
    "on_form_submit": {
      "actions": [
        {
          "id": "validate_input",
          "type": "validation"
        },
        {
          "id": "calculate_allocation",
          "type": "skill_invoke"
        }
      ]
    }
  }
}
```

### governance.json

Location: `.claude/governance/governance.json`

```json
{
  "policies": {
    "investment_guidelines": {
      "rules": [
        {
          "id": "equity_exposure_limit",
          "description": "Limit equity by age"
        }
      ]
    }
  }
}
```

### observability.json

Location: `.claude/observability/observability.json`

```json
{
  "logging": {
    "level": "INFO",
    "format": "structured"
  },
  "metrics": {
    "interval_seconds": 60
  }
}
```

---

## Integration with Streamlit App

### Updated app.py

```python
import asyncio
from framework_implementation import InvestmentAdvisoryFramework
import streamlit as st

# Initialize framework
@st.cache_resource
def get_framework():
    framework = InvestmentAdvisoryFramework()
    framework.initialize()
    return framework

framework = get_framework()

# Process form submission
if submit_button:
    user_data = {
        "age": age,
        "monthly_income": monthly_income,
        "monthly_savings": monthly_savings,
        "risk_preference": risk_preference,
        "investment_goal": investment_goal
    }
    
    # Use framework
    result = asyncio.run(framework.process_investment_request(
        user_data,
        user_id=st.session_state.get("user_id", "anonymous"),
        trace_id=st.session_state.get("trace_id", "trace_default")
    ))
    
    if result["status"] == "success":
        # Display results
        st.success("✅ Recommendations generated!")
        
        # Show allocation
        st.write("### Allocation")
        st.json(result["allocation"])
        
        # Show metrics
        st.write("### Metrics")
        st.json(result["metrics"])
        
        # Show compliance status
        if result["compliant"]:
            st.info("✅ Compliant with all policies")
        else:
            st.warning(f"⚠️ Policy violations: {result['violations']}")
```

---

## Best Practices

### 1. Skills

- **Single Responsibility:** Each skill does one thing well
- **Testable:** Skills should be easily testable in isolation
- **Documented:** Include input/output documentation
- **Versioned:** Track skill versions for compatibility

### 2. Subagents

- **Specialize:** Use different agents for different domains
- **Resource Aware:** Use appropriate models (Haiku for simple, Opus for complex)
- **Monitored:** Track agent performance and costs
- **Composable:** Agents should work well together

### 3. Hooks

- **Fast:** Hooks should execute quickly
- **Idempotent:** Should be safe to run multiple times
- **Non-blocking:** Use async for I/O operations
- **Error-safe:** Always have error handlers

### 4. Governance

- **Clear Rules:** Policies should be explicit and unambiguous
- **Enforceable:** All rules should be automatically checkable
- **Auditable:** All policy decisions should be logged
- **Updatable:** Policies should be easy to update

### 5. Observability

- **Contextual:** Include trace IDs and user IDs in all logs
- **Structured:** Use structured logging for easy parsing
- **Complete:** Log both successes and failures
- **Actionable:** Metrics should prompt action when thresholds are exceeded

---

## Example: End-to-End Flow with Framework

```python
import asyncio
from framework_implementation import InvestmentAdvisoryFramework

async def complete_flow():
    # 1. Initialize framework
    framework = InvestmentAdvisoryFramework()
    framework.initialize()
    
    # 2. Register hook
    async def on_success(context):
        print(f"✅ Success: {context}")
    
    from framework_implementation import Hook, HookType
    hook = Hook(
        id="success-handler",
        name="Success Handler",
        event="recommendation_generated",
        hook_type=HookType.ON_SUCCESS,
        handler=on_success
    )
    framework.hook_registry.register_hook(hook)
    
    # 3. Process request
    user_data = {
        "age": 35,
        "monthly_income": 80000,
        "monthly_savings": 15000,
        "risk_preference": "Medium",
        "investment_goal": "Long-term"
    }
    
    result = await framework.process_investment_request(
        user_data,
        user_id="user_001",
        trace_id="trace_001"
    )
    
    # 4. Trigger success hook
    await framework.hook_registry.trigger_hooks(
        "recommendation_generated",
        {"result": result}
    )
    
    # 5. View audit trail
    audit_history = framework.audit_trail.get_audit_history(user_id="user_001")
    print("Audit Trail:", audit_history)
    
    # 6. Get metrics
    metrics = framework.metrics_collector.get_metrics_summary()
    print("Metrics:", metrics)
    
    print("Complete!")

asyncio.run(complete_flow())
```

---

## Deployment Checklist

- [ ] All configurations loaded from `.claude/` files
- [ ] All skills registered and tested
- [ ] All subagents configured with appropriate models
- [ ] All hooks registered for key events
- [ ] Governance policies validated
- [ ] Observability collection verified
- [ ] Audit trail storage configured
- [ ] Error handling tested
- [ ] Load testing completed
- [ ] Security review passed

---

## Monitoring & Maintenance

### Key Metrics to Monitor

```
✓ Skills execution time
✓ Subagent response time
✓ Hook execution success rate
✓ Policy violation rate
✓ Audit trail growth
✓ Error rate
✓ Concurrent user load
```

### Regular Tasks

```
Daily:
- Check error logs
- Verify audit trail recording
- Monitor metric growth

Weekly:
- Review policy violations
- Analyze subagent performance
- Check hook execution patterns

Monthly:
- Policy effectiveness review
- Framework optimization
- Performance trend analysis
```

---

## Troubleshooting

### Issue: Skill not responding

```python
# Check skill status
skill = framework.skills["skill-id"]
print(f"Calls: {skill.call_count}, Avg Time: {skill.total_time_ms/max(1, skill.call_count):.1f}ms")
```

### Issue: Policy violations

```python
# Debug policy validation
is_compliant, violations = framework.policy_validator.validate(allocation, profile)
for violation in violations:
    print(f"Violation: {violation}")
```

### Issue: Hook not triggering

```python
# Check hook status
hooks = framework.hook_registry.hooks.get("event_name", [])
print(f"Registered hooks: {len(hooks)}")
for hook in hooks:
    print(f"  - {hook.name}: enabled={hook.enabled}")
```

---

## Resources

- **ADVANCED_ARCHITECTURE.md** - Detailed architecture documentation
- **framework_implementation.py** - Python implementation
- **.claude/** - Configuration files directory
- **app.py** - Streamlit application

---

## Next Steps

1. Deploy framework to production
2. Connect to real MCP servers
3. Implement additional policies
4. Set up monitoring dashboards
5. Train team on framework usage

---

**Version:** 1.0.0
**Last Updated:** July 25, 2026
**Status:** Complete
