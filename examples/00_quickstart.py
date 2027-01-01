"""WhitePact quickstart: one ALLOW, one REQUIRE_APPROVAL and one DENY.

Run: pip install rai-governance-platform && python examples/00_quickstart.py
"""

from responsibleai.governance import (
    ActionRequest,
    AgentContext,
    IdentityContext,
    WhitePactRuntimeGateway,
)
from responsibleai.governance.models import AuthorityContext

identity = IdentityContext(identity_id="agent-1", kind="agent", org_id="acme")
agent = AgentContext(identity=identity, agent_id="agent-1", framework="langgraph")

# What this agent has been delegated to do, and which actions need a human.
authority = AuthorityContext(
    delegated_by="treasury-manager",
    granted_action_types=frozenset({"invoice.read", "payment.execute"}),
    require_approval_for=frozenset({"payment.execute"}),
)

gateway = WhitePactRuntimeGateway()
for action_type, target, args in [
    ("invoice.read", "invoice-4471", {}),
    ("payment.execute", "vendor-778", {"amount_usd": 8_500.0}),
    ("user.delete", "user-42", {}),
]:
    action = ActionRequest(agent=agent, action_type=action_type, target=target, arguments=args)
    decision = gateway.evaluate(action=action, authority=authority)
    print(f"{action_type:16} -> {decision.decision.value}")
