# Advanced Architecture: Skills, Subagents, Hooks, MCP & Governance

## 📋 Table of Contents

1. [Skills Framework](#skills-framework)
2. [Subagents & Orchestration](#subagents--orchestration)
3. [Hooks System](#hooks-system)
4. [MCP Integration](#mcp-integration)
5. [Governance Framework](#governance-framework)
6. [Observability & Traceability](#observability--traceability)

---

## Skills Framework

### What Are Skills?

Skills are reusable, encapsulated capabilities that can be invoked by agents, hooks, or the main application. They implement specific business logic in isolation.

### Available Skills

#### 1. **Investment Calculator** (`investment-calculator`)
**Purpose:** Calculate personalized investment allocations

```json
Input:
{
  "age": 28,
  "monthly_income": 60000,
  "monthly_savings": 15000,
  "risk_preference": "High",
  "investment_goal": "Long-term"
}

Output:
{
  "allocation": {
    "Fixed Deposit": 0.0,
    "Recurring Deposit": 1.7,
    "Mutual Funds": 34.2,
    "Bonds": 4.3,
    "Equity": 59.8
  },
  "monthly_breakdown": {...},
  "metrics": {...}
}
```

**Validation Rules:**
- Age: 18-80
- Income: > ₹10,000
- Savings: > ₹1,000 and ≤ Income
- Risk: Low/Medium/High
- Goal: Short/Medium/Long-term

**Performance SLA:**
- Response Time: < 500ms
- Success Rate: > 99%
- Availability: 24/7

#### 2. **Portfolio Analyzer** (`portfolio-analyzer`)
**Purpose:** Analyze and compare investment portfolios

**Capabilities:**
- Portfolio composition analysis
- Performance comparison
- Risk metrics calculation
- Optimization suggestions

#### 3. **Risk Assessor** (`risk-assessor`)
**Purpose:** Assess investment risk profile

**Capabilities:**
- Risk tolerance evaluation
- Exposure analysis
- Risk-adjusted metrics
- Portfolio risk scoring

#### 4. **Goal Tracker** (`goal-tracker`)
**Purpose:** Track investment goals and progress

**Capabilities:**
- Goal planning
- Progress tracking
- Milestone calculation
- Performance reporting

### Skill Configuration

Location: `.claude/skills.json`

```json
{
  "skills": [
    {
      "id": "investment-calculator",
      "name": "Investment Calculator",
      "enabled": true,
      "version": "1.0.0",
      "triggers": ["calculate", "allocation", "investment"],
      "permissions": [
        "read:user_profile",
        "write:recommendations",
        "execute:calculations"
      ]
    }
  ]
}
```

---

## Subagents & Orchestration

### What Are Subagents?

Subagents are specialized AI agents that handle specific domains or tasks:

#### 1. **Investment Advisor** (Highest Reasoning)
- **Model:** claude-opus-5
- **Reasoning:** high
- **Role:** Personalized investment recommendations
- **Tools:** investment-calculator, portfolio-analyzer, risk-assessor
- **SLA:** < 2s response time

#### 2. **Risk Analyst** (Medium Reasoning)
- **Model:** claude-sonnet-5
- **Reasoning:** medium
- **Role:** Risk analysis and assessment
- **Tools:** risk-assessor, portfolio-analyzer
- **SLA:** < 1.5s response time

#### 3. **Goal Planner** (Medium Reasoning)
- **Model:** claude-sonnet-5
- **Reasoning:** medium
- **Role:** Goal planning and tracking
- **Tools:** goal-tracker, portfolio-analyzer
- **SLA:** < 1.5s response time

#### 4. **Education Tutor** (Low Reasoning)
- **Model:** claude-haiku-4-5
- **Reasoning:** low
- **Role:** Investment education
- **Tools:** None
- **SLA:** < 1s response time

### Orchestration Configuration

Location: `.claude/agents/agents.json`

```json
{
  "orchestration": {
    "enabled": true,
    "parallel_execution": true,
    "max_parallel_agents": 3,
    "timeout_ms": 5000,
    "retry_policy": {
      "max_retries": 3,
      "backoff_ms": 100
    }
  }
}
```

### When to Invoke Each Agent

```
User Request
    ↓
├─→ Calculate Allocation
│   └─→ Invoke: Investment Advisor
│       └─→ Use: investment-calculator skill
│
├─→ Analyze Risk
│   └─→ Invoke: Risk Analyst (parallel)
│       └─→ Use: risk-assessor skill
│
├─→ Track Goals
│   └─→ Invoke: Goal Planner (parallel)
│       └─→ Use: goal-tracker skill
│
└─→ Learn About Investing
    └─→ Invoke: Education Tutor
        └─→ No skills needed
```

---

## Hooks System

### What Are Hooks?

Hooks are event-driven mechanisms that trigger actions based on specific events or conditions in the application lifecycle.

### Available Hooks

Location: `.claude/hooks/hooks.json`

#### 1. **Form Submission** (`on_form_submit`)
**Trigger:** User submits investment profile form

**Actions:**
1. Validate input
2. Calculate allocation (investment-calculator skill)
3. Log submission
4. Track event (analytics)

**Error Handling:**
- Validation errors: Show user message
- Calculation errors: Use fallback

**Success Response:**
- Show results immediately
- Send notification

#### 2. **Profile Change** (`on_profile_change`)
**Trigger:** User changes profile values

**Actions:**
1. Update savings rate display (debounced 500ms)
2. Validate profile consistency
3. Log changes

#### 3. **Scenario Compare** (`on_scenario_compare`)
**Trigger:** User clicks compare button

**Actions:**
1. Prepare scenario data
2. Invoke Portfolio Analyzer (parallel)
3. Format comparison results
4. Track comparison event

#### 4. **Recommendation Generated** (`on_recommendation_generated`)
**Trigger:** Allocation calculated

**Actions:**
1. Validate against policies (governance)
2. Add disclaimers (compliance)
3. Encrypt sensitive data (security)
4. Log for audit (traceability)
5. Store recommendation (persistence)

#### 5. **Global Error Handler** (`on_error`)
**Trigger:** Any error occurs

**Critical Actions:**
1. Log error with full stack trace
2. Notify support (if severity >= high)
3. Track incident

#### 6. **User Feedback** (`on_user_feedback`)
**Trigger:** User submits feedback

**Actions:**
1. Validate feedback
2. Categorize (bug/feature/improvement)
3. Log feedback
4. Notify teams (support + product)

### Hook Execution Model

```
Event Occurs
    ↓
Hook Triggered
    ↓
Actions Executed (async, with retry)
    ↓
Error Handling Applied
    ↓
Success Handlers Applied
    ↓
Complete
```

### Error Handling in Hooks

```json
{
  "error_handlers": [
    {
      "error_type": "validation_error",
      "action": "show_user_message",
      "message": "Please check your input values"
    },
    {
      "error_type": "calculation_error",
      "action": "fallback_calculation",
      "message": "Using default allocation"
    }
  ]
}
```

---

## MCP Integration

### What Is MCP?

Model Context Protocol (MCP) enables the app to connect with external services and data sources seamlessly.

### MCP Servers

Location: `.claude/mcp/mcp-config.json`

#### 1. **Market Data Provider**
**Purpose:** Real-time market data and indices

**Endpoints:**
- `GET /api/v1/mutual-funds/{fund_id}/returns`
- `GET /api/v1/market/sentiment`
- `GET /api/v1/economic/inflation`

**Rate Limits:** 1000 req/sec
**Cache TTL:** 300 seconds
**Authentication:** API Key

**Use Cases:**
- Get current mutual fund returns
- Analyze market sentiment
- Track inflation data

#### 2. **Blockchain Provider**
**Purpose:** Cryptocurrency and blockchain data

**Capabilities:**
- Get crypto prices
- Get blockchain metrics
- Verify transactions

**Authentication:** OAuth2

#### 3. **Compliance Service**
**Purpose:** Regulatory compliance checks

**Endpoints:**
- `POST /api/v1/validate/allocation`
- `POST /api/v1/check/regulations`

**Critical:** Yes
**Use Cases:**
- Validate investment allocations
- Check regulatory compliance
- Verify KYC/AML

#### 4. **Audit Logger Service**
**Purpose:** Comprehensive audit logging

**Capabilities:**
- Log all actions
- Generate audit reports
- Track data access

**Critical:** No
**Retention:** 365 days

#### 5. **Notification Service**
**Purpose:** Multi-channel notifications

**Channels:**
- Email
- SMS
- Push notifications
- Telegram

**Use Cases:**
- Send recommendations
- Alert on policy violations
- Notify support teams

#### 6. **Data Analytics Service**
**Purpose:** User behavior analytics

**Capabilities:**
- Track events
- Analyze user behavior
- Generate reports
- Predict trends

### Integration Points

```
Application Layer
    ↓
┌─────────────────────────────────────┐
│ Hooks & Skills                      │
├─────────────────────────────────────┤
│ ├─→ Investment Calculator           │
│ ├─→ Portfolio Analyzer              │
│ └─→ Form Submit Handler             │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ MCP Layer                           │
├─────────────────────────────────────┤
│ ├─→ Market Data Provider            │
│ ├─→ Compliance Service              │
│ ├─→ Audit Logger                    │
│ ├─→ Notifications                   │
│ └─→ Analytics                       │
└─────────────────────────────────────┘
```

### Plugins

#### 1. **Financial Calculator Plugin**
```python
# plugins/financial_calculator.py
def calculate_cagr(initial, final, years):
    """Calculate Compound Annual Growth Rate"""
    return (final/initial)**(1/years) - 1

def calculate_returns(principal, rate, years):
    """Calculate investment returns"""
    return principal * (1 + rate)**years

def calculate_tax_implications(income, tax_rate):
    """Calculate tax impact"""
    return income * tax_rate
```

**Functions:**
- calculate_cagr
- calculate_returns
- calculate_tax_implications

#### 2. **Data Visualization Plugin**
**Functions:**
- render_chart
- render_dashboard
- export_visualization

#### 3. **Export Plugin**
**Functions:**
- export_to_pdf
- export_to_excel
- export_to_json

---

## Governance Framework

### Policy Management

Location: `.claude/governance/governance.json`

#### 1. **Investment Guidelines Policy**
**Priority:** Critical

**Rules:**

| Rule | Condition | Action |
|------|-----------|--------|
| Age Validation | age >= 18 | Reject if violated |
| Savings Validation | savings ≤ income | Warn if violated |
| Equity Exposure Limit | By age group | Adjust allocation |
| Diversification | >= 3 categories | Warn if violated |
| Risk Matching | Allocation matches risk | Adjust allocation |

**Equity Exposure Limits:**
```
Age 25: ≤ 100%
Age 30: ≤ 95%
Age 40: ≤ 80%
Age 50: ≤ 60%
Age 60: ≤ 40%
Age 70: ≤ 25%
```

#### 2. **Data Privacy Policy**
**Priority:** Critical

**Rules:**
- All sensitive data must be encrypted
- User data retained for max 90 days
- Only authorized users can access data
- User consent required before processing

#### 3. **Compliance Policy**
**Priority:** Critical

**Rules:**
- Educational disclaimers required
- KYC verification needed
- AML checks required

### Role-Based Access Control

```
User (End User)
├─ Permissions:
│  ├─ view:own_profile
│  ├─ create:recommendations
│  ├─ view:own_recommendations
│  └─ read:educational_content
└─ Restrictions:
   ├─ cannot:modify_system_settings
   ├─ cannot:access_other_users_data
   └─ cannot:edit_policies

Advisor (Financial Advisor)
├─ Permissions:
│  ├─ view:all_profiles
│  ├─ create:recommendations
│  ├─ edit:recommendations
│  ├─ view:all_recommendations
│  └─ manage:users
└─ Restrictions:
   ├─ cannot:modify_system_settings
   └─ cannot:edit_policies

Admin (System Administrator)
├─ Permissions:
│  └─ full:access
└─ Restrictions: None
```

### Policy Validation Flow

```
Recommendation Generated
    ↓
Invoke Governance Check
    ↓
├─→ Check Investment Guidelines
│   ├─→ Age validation
│   ├─→ Equity limits
│   └─→ Diversification
│
├─→ Check Data Privacy
│   ├─→ Encryption status
│   └─→ Consent verified
│
└─→ Check Compliance
    ├─→ Disclaimer added
    └─→ KYC/AML checks
    
    ↓
All Passed?
    ├─→ YES: Allow recommendation
    └─→ NO: Block or adjust
```

---

## Observability & Traceability

### Logging

Location: `.claude/observability/observability.json`

**Log Format:** Structured JSON

**Outputs:**
- File: `logs/application.log` (daily rotation, 30-day retention)
- Console: Pretty format
- Remote: ELK stack or similar

**Log Levels:**
```
DEBUG    → Detailed diagnostic info
INFO     → General information
WARNING  → Warning messages
ERROR    → Error events
CRITICAL → Critical failures
```

**Structured Fields:**
```json
{
  "timestamp": "2026-07-25T10:30:45Z",
  "level": "INFO",
  "logger_name": "investment_advisor",
  "message": "Recommendation generated",
  "user_id": "user_12345",
  "request_id": "req_abc123",
  "trace_id": "trace_xyz789",
  "span_id": "span_456def"
}
```

### Metrics Collection

**Collection Interval:** 60 seconds

**Key Metrics:**

| Metric | Type | Description | Labels |
|--------|------|-------------|--------|
| http_requests_total | counter | Total HTTP requests | method, path, status |
| http_request_duration_ms | histogram | Request duration | method, path |
| calculation_time_ms | histogram | Calculation time | calculation_type |
| active_users | gauge | Currently active users | — |
| recommendations_generated | counter | Total recommendations | recommendation_type, profile_type |
| error_rate | gauge | Error rate % | — |
| api_latency_p50 | gauge | API latency P50 | — |
| api_latency_p99 | gauge | API latency P99 | — |

**Export:** Prometheus format

### Distributed Tracing

**Tracer:** Jaeger
**Sample Rate:** 10%
**Protocol:** UDP

**Trace Spans:**
```
form_submission
├─ user_input_capture
├─ validation
└─ calculation

investment_calculation
├─ age_analysis
├─ risk_assessment
├─ goal_matching
└─ allocation_computation

skill_invocation
├─ skill_preparation
├─ skill_execution
└─ result_processing

subagent_execution
├─ agent_initialization
├─ tool_invocation
└─ response_generation

mcp_call
├─ connection_setup
├─ request_execution
└─ response_handling

policy_validation
├─ policy_check
├─ rule_evaluation
└─ violation_handling
```

### Alerting Rules

**High Error Rate Alert**
```json
{
  "condition": "error_rate > 5%",
  "duration": "5 minutes",
  "severity": "high",
  "actions": [
    "send_alert",
    "create_incident",
    "notify_oncall"
  ]
}
```

**Calculation Timeout Alert**
```json
{
  "condition": "calculation_time_ms > 5000",
  "duration": "1 minute",
  "severity": "high",
  "actions": [
    "send_alert",
    "retry_calculation"
  ]
}
```

**API Latency P99 Alert**
```json
{
  "condition": "api_latency_p99 > 2000ms",
  "duration": "10 minutes",
  "severity": "medium",
  "actions": [
    "send_alert",
    "scale_resources"
  ]
}
```

**Compliance Violation Alert**
```json
{
  "condition": "compliance_check_failed",
  "duration": "immediate",
  "severity": "critical",
  "actions": [
    "block_operation",
    "send_alert",
    "create_incident",
    "escalate"
  ]
}
```

### Dashboards

#### System Overview Dashboard
- Request Rate (line chart)
- Error Rate (gauge)
- Active Users (gauge)
- API Latency P50/P99 (line chart)

#### Recommendations Analytics Dashboard
- Recommendations Generated (counter)
- Calculation Performance (histogram)
- Profile Distribution (pie chart)

#### Compliance Dashboard
- Policy Violations (counter)
- Validation Status (status indicator)
- Audit Events (timeline)

### Health Checks

**Interval:** 30 seconds

**Checks:**
1. API Health (`GET /health`)
2. Database Health (test query)
3. Cache Health (ping operation)
4. MCP Servers Health (all critical servers)

**Failure Threshold:** 3 failures in 5-minute window

### Request Tracking

**Tracking Fields:**
- Correlation ID (auto-generated)
- Trace ID (auto-generated)
- User ID
- Request Path
- Method
- Status Code
- Response Time (ms)
- Error Message

**Headers:**
- X-Correlation-ID
- X-Trace-ID

### Audit Trail

**Events Tracked:**
- Recommendation generated
- Policy check performed
- User access
- Data access
- Configuration change
- Alert triggered
- Incident created

**Retention:** 365 days

**Audit Record Format:**
```json
{
  "timestamp": "2026-07-25T10:30:45Z",
  "trace_id": "trace_xyz789",
  "user_id": "user_12345",
  "event_type": "recommendation_generated",
  "resource": "investment_allocation",
  "action": "create",
  "status": "success",
  "details": {
    "allocation_id": "alloc_123",
    "age": 28,
    "risk_level": "High"
  }
}
```

---

## Integration Example: End-to-End Flow

### Scenario: User Submits Investment Profile

```
1. User enters data and clicks "Get My Recommendations"
   ↓
2. Hook: on_form_submit triggered
   ├─→ Action: validate_input
   │   └─→ Check age, income, savings ranges
   ├─→ Action: calculate_allocation
   │   └─→ Invoke: investment-calculator skill
   ├─→ Action: log_submission (INFO level)
   └─→ Action: track_event (analytics)
   
3. Investment-calculator skill executes
   ├─→ Apply age-based foundation
   ├─→ Apply risk adjustment
   └─→ Apply goal adjustment
   
4. Result: Allocation calculated
   ├─→ Trigger: on_recommendation_generated hook
   │   ├─→ Action: validate_recommendation (governance)
   │   │   └─→ Check policies against result
   │   ├─→ Action: add_disclaimer (compliance)
   │   ├─→ Action: encrypt_sensitive_data (security)
   │   ├─→ Action: log_recommendation (traceability)
   │   └─→ Action: send_to_storage (persistence)
   
5. MCP Integration:
   ├─→ Compliance Service validates allocation
   ├─→ Audit Logger logs the recommendation
   └─→ Analytics service tracks the event
   
6. Distributed Trace:
   ├─→ Record form_submission span
   ├─→ Record investment_calculation span
   ├─→ Record policy_validation span
   └─→ Metrics collected
   
7. Response sent to user
   ├─→ Show allocation
   ├─→ Show pie chart
   ├─→ Show explanation
   └─→ Display disclaimer
   
8. Success Log Created:
   {
     "timestamp": "...",
     "level": "INFO",
     "event": "recommendation_generated",
     "user_id": "...",
     "trace_id": "...",
     "status": "success"
   }
```

---

## Implementation Guide

### Setting Up the Framework

1. **Initialize Folders:**
   ```bash
   mkdir -p .claude/{skills,agents,hooks,governance,observability,mcp}
   ```

2. **Copy Configuration Files:**
   ```bash
   cp skills.json .claude/
   cp agents.json .claude/agents/
   cp hooks.json .claude/hooks/
   cp mcp-config.json .claude/mcp/
   cp governance.json .claude/governance/
   cp observability.json .claude/observability/
   ```

3. **Enable in Application:**
   ```python
   from .claude.skills import load_skills
   from .claude.agents import load_agents
   from .claude.hooks import register_hooks
   from .claude.governance import apply_governance
   from .claude.observability import setup_observability
   
   # Load frameworks
   skills = load_skills()
   agents = load_agents()
   hooks = register_hooks()
   governance = apply_governance()
   observability = setup_observability()
   ```

### Performance Considerations

**Target Response Times:**
- Investment Calculation: < 500ms
- Subagent Response: < 2s
- Full Recommendation: < 3s

**Scalability:**
- Parallel Agents: Up to 3
- Concurrent Users: 1000+
- Throughput: 100+ recommendations/sec

**Reliability:**
- Success Rate: > 99%
- Availability: 99.9%
- Error Rate: < 0.1%

---

## File Structure

```
.claude/
├── skills.json                      # Skills configuration
├── skills/
│   └── investment-calculator.md     # Skill details
├── agents.json                      # Subagents configuration
├── agents/
│   ├── investment-advisor.md
│   ├── risk-analyst.md
│   ├── goal-planner.md
│   └── education-tutor.md
├── hooks.json                       # Hooks configuration
├── hooks/
│   ├── form-submit-handler.md
│   └── error-handler.md
├── mcp/
│   ├── mcp-config.json             # MCP servers
│   └── plugins/
│       ├── financial_calculator.py
│       ├── visualization.py
│       └── export.py
├── governance/
│   ├── governance.json             # Policies & RBAC
│   └── policies/
│       ├── investment-guidelines.md
│       └── compliance.md
└── observability/
    ├── observability.json          # Logging, metrics, tracing
    └── dashboards/
        ├── overview-dashboard.json
        ├── recommendations-dashboard.json
        └── compliance-dashboard.json
```

---

## Summary

This advanced architecture provides:

✅ **Skills:** Reusable, encapsulated business logic
✅ **Subagents:** Specialized AI agents for different domains
✅ **Hooks:** Event-driven automation and workflows
✅ **MCP:** Integration with external services
✅ **Governance:** Policy enforcement and compliance
✅ **Observability:** Complete monitoring and traceability

Together, these components create an enterprise-grade, auditable, and scalable investment advisory system.
