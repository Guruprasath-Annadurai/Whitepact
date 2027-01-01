<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/whitepact-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/whitepact-logo-light.png">
    <img alt="WhitePact" src="https://raw.githubusercontent.com/Guruprasath-Annadurai/Whitepact/main/docs/assets/whitepact-logo-light.png" width="480">
  </picture>
</p>

<p align="center"><strong>The trust layer between AI and action.</strong></p>

[![Tests](https://github.com/Guruprasath-Annadurai/Whitepact/actions/workflows/tests.yml/badge.svg)](https://github.com/Guruprasath-Annadurai/Whitepact/actions/workflows/tests.yml)
[![PyPI](https://img.shields.io/pypi/v/rai-governance-platform)](https://pypi.org/project/rai-governance-platform/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

WhitePact is an authorization layer for AI agents. An agent proposes a tool call; WhitePact decides whether it may run, using explicit policy rather than another model call, pauses risky actions for a human, and keeps a tamper-evident record of every decision.

Published on PyPI as [`rai-governance-platform`](https://pypi.org/project/rai-governance-platform/) (MIT licence, Python 3.11+).

```bash
pip install rai-governance-platform
pip install "rai-governance-platform[mcp]"   # with the MCP server
```

## Quickstart

```python
from responsibleai.governance import (
    ActionRequest, AgentContext, IdentityContext, WhitePactRuntimeGateway,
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
    print(action_type, "->", gateway.evaluate(action=action, authority=authority).decision.value)
```

```text
invoice.read -> ALLOW
payment.execute -> REQUIRE_APPROVAL
user.delete -> DENY
```

For the full flow, with delegation, human approval, redaction, workflow rules and a hash-chained evidence bundle that verifies offline, run [`examples/08_whitepact_enterprise_scenario.py`](examples/08_whitepact_enterprise_scenario.py) (needs `pip install "rai-governance-platform[dashboard]"`).

To run the MCP server over stdio: `whitepact-mcp`.

---

## How a decision works

```mermaid
flowchart LR
    A[Agent proposes<br/>a tool call] --> G[Gateway]
    G --> P[Policy engine<br/>deterministic, no LLM]
    P --> D{Decision}
    D -->|ALLOW| X[Action runs]
    D -->|ALLOW_WITH_REDACTION| R[Runs with data redacted]
    D -->|REQUIRE_APPROVAL| H[Waits for a human]
    D -->|DENY| N[Blocked]
    D -->|QUARANTINE| Q[Held for review]
    P --> E[(Hash-chained<br/>evidence record)]
```

- **Five outcomes:** `ALLOW`, `ALLOW_WITH_REDACTION`, `REQUIRE_APPROVAL`, `DENY` and `QUARANTINE`.
- **No model in the loop:** the policy engine and gateway make no LLM calls, so the same request always gets the same decision.
- **Human approval:** risky actions wait for an authorized reviewer instead of running.
- **Evidence:** every decision is stored as a record linked by hash to the one before it, so a changed or missing record can be detected.

---

## Integrations

- **MCP server** (`whitepact-mcp`) for MCP-compatible agents and clients
- **LangGraph** approval gate
- **LangChain** middleware
- **Google ADK** toolset
- **A2A** adapter

---

## Also in the package

Guardrails for personal data and toxicity, hallucination and bias checks, trust scoring, cost tracking with model routing, and drift monitoring. These sit alongside the authorization layer and can be used on their own.

---

## Project layout

| Path | What's there |
| --- | --- |
| `src/responsibleai/governance/` | Policy engine, gateway, approvals, evidence records |
| `src/responsibleai/mcp/` | MCP server, tools and resources |
| `src/responsibleai/integrations/` | LangGraph, LangChain, Google ADK and A2A adapters |
| `src/responsibleai/dashboard/` | FastAPI dashboard |
| `src/responsibleai/db/` | Async SQLAlchemy repositories for PostgreSQL |
| `examples/` | Runnable examples, from a trust score to a full governance pipeline |
| `tests/` | pytest suite |

The historical package and import names (`rai-governance-platform`, `responsibleai`) are kept for compatibility; WhitePact is the product name.

---

## Running the tests

```bash
pip install -e ".[dev,dashboard,sso]" rich
pytest --no-cov
```

---

## Status

The published package is versioned on PyPI; see [CHANGELOG.md](CHANGELOG.md). Report security issues as described in [SECURITY.md](SECURITY.md). Passing tests and a published package are not a security certification; check the release notes for each version before relying on it.

## Licence and contact

MIT licence, see [LICENSE](LICENSE). Built by **Guruprasath Annadurai** · [github.com/Guruprasath-Annadurai](https://github.com/Guruprasath-Annadurai)
