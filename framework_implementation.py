"""
Advanced Framework Implementation
Skills, Subagents, Hooks, MCP & Governance Integration

This module provides the implementation layer for the advanced architecture.
"""

import json
import logging
import asyncio
from typing import Dict, List, Any, Callable, Optional
from datetime import datetime
from dataclasses import dataclass, asdict
from enum import Enum

# ============================================================================
# LOGGING SETUP
# ============================================================================

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ============================================================================
# SKILLS FRAMEWORK
# ============================================================================

@dataclass
class SkillInput:
    """Input data for a skill"""
    age: int
    monthly_income: float
    monthly_savings: float
    risk_preference: str
    investment_goal: str

    def validate(self) -> tuple[bool, str]:
        """Validate input parameters"""
        if self.age < 18 or self.age > 80:
            return False, "Age must be between 18 and 80"
        if self.monthly_income < 10000:
            return False, "Monthly income must be at least ₹10,000"
        if self.monthly_savings < 1000:
            return False, "Monthly savings must be at least ₹1,000"
        if self.monthly_savings > self.monthly_income:
            return False, "Monthly savings cannot exceed income"
        if self.risk_preference not in ["Low", "Medium", "High"]:
            return False, f"Invalid risk preference: {self.risk_preference}"
        if self.investment_goal not in ["Short-term", "Medium-term", "Long-term"]:
            return False, f"Invalid investment goal: {self.investment_goal}"
        return True, "Valid"


@dataclass
class SkillOutput:
    """Output from a skill"""
    allocation: Dict[str, float]
    monthly_breakdown: Dict[str, float]
    metrics: Dict[str, float]
    explanation: str


class Skill:
    """Base skill class"""

    def __init__(self, id: str, name: str, version: str = "1.0.0"):
        self.id = id
        self.name = name
        self.version = version
        self.call_count = 0
        self.total_time_ms = 0

    async def execute(self, input_data: SkillInput) -> SkillOutput:
        """Execute the skill (to be overridden)"""
        raise NotImplementedError

    def log_execution(self, duration_ms: float):
        """Log skill execution metrics"""
        self.call_count += 1
        self.total_time_ms += duration_ms
        logger.info(
            f"Skill '{self.name}' executed in {duration_ms:.1f}ms",
            extra={"skill_id": self.id, "duration_ms": duration_ms}
        )


class InvestmentCalculatorSkill(Skill):
    """Investment calculator skill implementation"""

    def __init__(self):
        super().__init__(
            id="investment-calculator",
            name="Investment Calculator"
        )

    async def execute(self, input_data: SkillInput) -> SkillOutput:
        """Calculate investment allocation"""
        is_valid, message = input_data.validate()
        if not is_valid:
            raise ValueError(message)

        # Calculate allocation
        allocation = self._calculate_allocation(input_data)

        # Calculate monthly breakdown
        monthly_breakdown = {
            category: (input_data.monthly_savings * percentage / 100)
            for category, percentage in allocation.items()
        }

        # Calculate metrics
        metrics = {
            "safety_focus": allocation.get("Fixed Deposit", 0) +
                          allocation.get("Recurring Deposit", 0) +
                          allocation.get("Bonds", 0),
            "growth_focus": allocation.get("Mutual Funds", 0) +
                          allocation.get("Equity", 0),
            "annual_savings": input_data.monthly_savings * 12
        }

        # Generate explanation
        explanation = self._generate_explanation(input_data, allocation)

        return SkillOutput(
            allocation=allocation,
            monthly_breakdown=monthly_breakdown,
            metrics=metrics,
            explanation=explanation
        )

    def _calculate_allocation(self, data: SkillInput) -> Dict[str, float]:
        """Calculate investment allocation"""
        # Base allocation by age
        if data.age < 30:
            allocation = {
                'Fixed Deposit': 10, 'Recurring Deposit': 10,
                'Mutual Funds': 25, 'Bonds': 15, 'Equity': 40
            }
        elif data.age < 45:
            allocation = {
                'Fixed Deposit': 15, 'Recurring Deposit': 15,
                'Mutual Funds': 25, 'Bonds': 20, 'Equity': 25
            }
        elif data.age < 60:
            allocation = {
                'Fixed Deposit': 20, 'Recurring Deposit': 20,
                'Mutual Funds': 20, 'Bonds': 25, 'Equity': 15
            }
        else:
            allocation = {
                'Fixed Deposit': 30, 'Recurring Deposit': 20,
                'Mutual Funds': 15, 'Bonds': 25, 'Equity': 10
            }

        # Adjust for risk
        if data.risk_preference == 'Low':
            allocation['Fixed Deposit'] += 10
            allocation['Equity'] = max(0, allocation['Equity'] - 20)
        elif data.risk_preference == 'High':
            allocation['Equity'] += 20
            allocation['Fixed Deposit'] = max(0, allocation['Fixed Deposit'] - 5)

        # Adjust for goal
        if data.investment_goal == 'Long-term':
            allocation['Equity'] += 10
            allocation['Fixed Deposit'] = max(0, allocation['Fixed Deposit'] - 7)

        # Normalize
        total = sum(allocation.values())
        return {k: (v / total) * 100 for k, v in allocation.items()}

    def _generate_explanation(self, data: SkillInput, allocation: Dict[str, float]) -> str:
        """Generate explanation for allocation"""
        return f"""
Your investment allocation is based on:
- Age: {data.age} years (affects growth vs safety balance)
- Risk Tolerance: {data.risk_preference} (influences equity exposure)
- Investment Goal: {data.investment_goal} (affects time horizon strategy)

Monthly Investment Plan:
- Safety Instruments (FD+RD+Bonds): {allocation.get('Fixed Deposit', 0) + allocation.get('Recurring Deposit', 0) + allocation.get('Bonds', 0):.1f}%
- Growth Instruments (MF+Equity): {allocation.get('Mutual Funds', 0) + allocation.get('Equity', 0):.1f}%

This allocation balances capital preservation with growth potential.
Always consult a financial advisor before investing.
        """


# ============================================================================
# SUBAGENTS FRAMEWORK
# ============================================================================

class AgentType(Enum):
    """Types of agents"""
    INVESTMENT_ADVISOR = "investment-advisor"
    RISK_ANALYST = "risk-analyst"
    GOAL_PLANNER = "goal-planner"
    EDUCATION_TUTOR = "education-tutor"


@dataclass
class AgentConfig:
    """Configuration for a subagent"""
    id: str
    name: str
    agent_type: AgentType
    model: str
    reasoning_effort: str
    tools: List[str]
    permissions: List[str]
    sla_response_time_ms: int


class Subagent:
    """Base subagent class"""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.execution_count = 0
        self.total_time_ms = 0

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the subagent"""
        raise NotImplementedError

    def log_execution(self, duration_ms: float, success: bool):
        """Log execution metrics"""
        self.execution_count += 1
        self.total_time_ms += duration_ms
        level = "INFO" if success else "WARNING"
        logger.log(
            logging.INFO if success else logging.WARNING,
            f"Agent '{self.config.name}' executed in {duration_ms:.1f}ms",
            extra={"agent_id": self.config.id, "duration_ms": duration_ms}
        )


class AgentOrchestrator:
    """Orchestrates multiple subagents"""

    def __init__(self):
        self.agents: Dict[str, Subagent] = {}
        self.parallel_execution = True
        self.max_parallel = 3

    def register_agent(self, agent: Subagent):
        """Register a subagent"""
        self.agents[agent.config.id] = agent
        logger.info(f"Registered agent: {agent.config.name}")

    async def execute_agents(self, agent_ids: List[str], input_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Execute multiple agents (optionally in parallel)"""
        if not self.parallel_execution:
            results = []
            for agent_id in agent_ids:
                result = await self.agents[agent_id].execute(input_data)
                results.append(result)
            return results
        else:
            tasks = [self.agents[aid].execute(input_data) for aid in agent_ids]
            return await asyncio.gather(*tasks)


# ============================================================================
# HOOKS FRAMEWORK
# ============================================================================

class HookType(Enum):
    """Types of hooks"""
    BEFORE_ACTION = "before"
    AFTER_ACTION = "after"
    ON_ERROR = "on_error"
    ON_SUCCESS = "on_success"


@dataclass
class Hook:
    """Hook definition"""
    id: str
    name: str
    event: str
    hook_type: HookType
    handler: Callable
    priority: int = 0
    enabled: bool = True


class HookRegistry:
    """Manages hooks"""

    def __init__(self):
        self.hooks: Dict[str, List[Hook]] = {}

    def register_hook(self, hook: Hook):
        """Register a hook"""
        if hook.event not in self.hooks:
            self.hooks[hook.event] = []
        self.hooks[hook.event].append(hook)
        self.hooks[hook.event].sort(key=lambda h: h.priority, reverse=True)
        logger.info(f"Registered hook: {hook.name}")

    async def trigger_hooks(self, event: str, context: Dict[str, Any]):
        """Trigger all hooks for an event"""
        if event not in self.hooks:
            return

        for hook in self.hooks[event]:
            if not hook.enabled:
                continue
            try:
                if asyncio.iscoroutinefunction(hook.handler):
                    await hook.handler(context)
                else:
                    hook.handler(context)
                logger.info(f"Hook executed: {hook.name}")
            except Exception as e:
                logger.error(f"Hook error: {hook.name} - {str(e)}")


# ============================================================================
# GOVERNANCE FRAMEWORK
# ============================================================================

@dataclass
class Policy:
    """Policy definition"""
    id: str
    name: str
    version: str
    enabled: bool
    priority: str  # "low", "medium", "high", "critical"
    rules: List[Dict[str, Any]]


class PolicyValidator:
    """Validates against policies"""

    def __init__(self):
        self.policies: Dict[str, Policy] = {}

    def register_policy(self, policy: Policy):
        """Register a policy"""
        self.policies[policy.id] = policy
        logger.info(f"Registered policy: {policy.name}")

    def validate(self, allocation: Dict[str, float], profile: Dict[str, Any]) -> tuple[bool, List[str]]:
        """Validate allocation against all policies"""
        violations = []

        # Check equity exposure limits by age
        age = profile.get("age")
        equity_pct = allocation.get("Equity", 0)

        equity_limits = {
            25: 100, 30: 95, 40: 80, 50: 60, 60: 40, 70: 25
        }

        for age_threshold, max_equity in sorted(equity_limits.items()):
            if age <= age_threshold and equity_pct > max_equity:
                violations.append(f"Equity {equity_pct:.1f}% exceeds limit {max_equity}% for age {age}")
                break

        # Check risk matching
        risk = profile.get("risk_preference")
        if risk == "Low" and equity_pct > 30:
            violations.append(f"High equity {equity_pct:.1f}% doesn't match Low risk profile")

        # Check diversification
        non_zero_categories = sum(1 for v in allocation.values() if v > 0)
        if non_zero_categories < 3:
            violations.append(f"Insufficient diversification: {non_zero_categories} categories")

        return len(violations) == 0, violations


# ============================================================================
# OBSERVABILITY FRAMEWORK
# ============================================================================

@dataclass
class MetricRecord:
    """A metric record"""
    timestamp: datetime
    metric_name: str
    metric_type: str  # "counter", "gauge", "histogram"
    value: float
    labels: Dict[str, str]


class MetricsCollector:
    """Collects and exports metrics"""

    def __init__(self):
        self.metrics: List[MetricRecord] = []

    def record_metric(self, metric_name: str, metric_type: str, value: float, labels: Dict[str, str] = None):
        """Record a metric"""
        record = MetricRecord(
            timestamp=datetime.now(),
            metric_name=metric_name,
            metric_type=metric_type,
            value=value,
            labels=labels or {}
        )
        self.metrics.append(record)
        logger.debug(f"Metric recorded: {metric_name} = {value}")

    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get metrics summary"""
        return {
            "total_metrics": len(self.metrics),
            "timestamp": datetime.now().isoformat(),
            "sample_metrics": [
                {
                    "name": m.metric_name,
                    "value": m.value,
                    "type": m.metric_type
                }
                for m in self.metrics[-10:]  # Last 10 metrics
            ]
        }


@dataclass
class AuditTrailEntry:
    """Audit trail entry"""
    timestamp: datetime
    trace_id: str
    user_id: str
    event_type: str
    resource: str
    action: str
    status: str
    details: Dict[str, Any]


class AuditTrail:
    """Maintains audit trail"""

    def __init__(self):
        self.entries: List[AuditTrailEntry] = []

    def log_action(self, trace_id: str, user_id: str, event_type: str,
                   resource: str, action: str, status: str, details: Dict[str, Any]):
        """Log an action"""
        entry = AuditTrailEntry(
            timestamp=datetime.now(),
            trace_id=trace_id,
            user_id=user_id,
            event_type=event_type,
            resource=resource,
            action=action,
            status=status,
            details=details
        )
        self.entries.append(entry)
        logger.info(f"Audit logged: {event_type} - {action}")

    def get_audit_history(self, trace_id: str = None, user_id: str = None) -> List[Dict[str, Any]]:
        """Get audit history filtered by trace_id or user_id"""
        result = []
        for entry in self.entries:
            if trace_id and entry.trace_id != trace_id:
                continue
            if user_id and entry.user_id != user_id:
                continue
            result.append(asdict(entry))
        return result


# ============================================================================
# MAIN FRAMEWORK CLASS
# ============================================================================

class InvestmentAdvisoryFramework:
    """Main framework integrating all components"""

    def __init__(self):
        self.skills: Dict[str, Skill] = {}
        self.agent_orchestrator = AgentOrchestrator()
        self.hook_registry = HookRegistry()
        self.policy_validator = PolicyValidator()
        self.metrics_collector = MetricsCollector()
        self.audit_trail = AuditTrail()

    def register_skill(self, skill: Skill):
        """Register a skill"""
        self.skills[skill.id] = skill
        logger.info(f"Registered skill: {skill.name}")

    def initialize(self):
        """Initialize the framework"""
        logger.info("Initializing Investment Advisory Framework...")

        # Register skills
        self.register_skill(InvestmentCalculatorSkill())

        # Register policies
        policy = Policy(
            id="investment-guidelines",
            name="Investment Guidelines Policy",
            version="1.0.0",
            enabled=True,
            priority="critical",
            rules=[]
        )
        self.policy_validator.register_policy(policy)

        logger.info("Framework initialized successfully!")

    async def process_investment_request(self, data: Dict[str, Any], user_id: str, trace_id: str) -> Dict[str, Any]:
        """Process an investment recommendation request"""
        logger.info(f"Processing request: {trace_id}")

        try:
            # Create input
            input_data = SkillInput(**data)
            is_valid, message = input_data.validate()

            if not is_valid:
                return {"status": "error", "message": message}

            # Invoke skill
            skill = self.skills["investment-calculator"]
            output = await skill.execute(input_data)

            # Validate against policies
            is_compliant, violations = self.policy_validator.validate(
                output.allocation,
                asdict(input_data)
            )

            if not is_compliant:
                logger.warning(f"Policy violations: {violations}")

            # Record metrics
            self.metrics_collector.record_metric(
                "recommendations_generated",
                "counter",
                1,
                {"profile_type": self._get_profile_type(input_data)}
            )

            # Audit log
            self.audit_trail.log_action(
                trace_id=trace_id,
                user_id=user_id,
                event_type="recommendation_generated",
                resource="investment_allocation",
                action="create",
                status="success",
                details=asdict(input_data)
            )

            return {
                "status": "success",
                "allocation": output.allocation,
                "monthly_breakdown": output.monthly_breakdown,
                "metrics": output.metrics,
                "explanation": output.explanation,
                "compliant": is_compliant,
                "violations": violations
            }

        except Exception as e:
            logger.error(f"Error processing request: {str(e)}")
            return {"status": "error", "message": str(e)}

    def _get_profile_type(self, data: SkillInput) -> str:
        """Determine profile type"""
        if data.age < 30 and data.risk_preference == "High":
            return "young-aggressive"
        elif data.age < 30:
            return "young-conservative"
        elif data.age < 50:
            return "middle-aged"
        else:
            return "near-retirement"

    def get_framework_status(self) -> Dict[str, Any]:
        """Get framework status"""
        return {
            "timestamp": datetime.now().isoformat(),
            "skills": len(self.skills),
            "agents": len(self.agent_orchestrator.agents),
            "metrics": self.metrics_collector.get_metrics_summary(),
            "audit_entries": len(self.audit_trail.entries)
        }


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

async def main():
    """Main example"""
    # Initialize framework
    framework = InvestmentAdvisoryFramework()
    framework.initialize()

    # Process request
    user_data = {
        "age": 28,
        "monthly_income": 60000,
        "monthly_savings": 15000,
        "risk_preference": "High",
        "investment_goal": "Long-term"
    }

    result = await framework.process_investment_request(
        user_data,
        user_id="user_12345",
        trace_id="trace_xyz789"
    )

    print("Result:", json.dumps(result, indent=2, default=str))
    print("\nFramework Status:", json.dumps(framework.get_framework_status(), indent=2, default=str))
    print("\nAudit Trail:", json.dumps(framework.audit_trail.get_audit_history(), indent=2, default=str))


if __name__ == "__main__":
    asyncio.run(main())
