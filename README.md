# WhitePact

**An authorization layer for AI agents.** An agent can propose an action; WhitePact decides whether it may run, using explicit policy rather than another model call, and keeps a tamper-evident record of every decision.

Published on PyPI as [`rai-governance-platform`](https://pypi.org/project/rai-governance-platform/) (Apache License 2.0 for releases after 1.2.6; Python 3.11+). This repository holds the source of the published release, version 1.2.6, with one optional payments module removed; everything else matches the PyPI release.

```bash
pip install "rai-governance-platform==1.2.6"
pip install "rai-governance-platform[mcp]==1.2.6"   # with the MCP server
```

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
pytest
```

---

## Status

The published package is versioned on PyPI. Passing tests and a published package are not a security certification; check the release notes for each version before relying on it.

## Licence and contact

Apache License 2.0, see [LICENSE](LICENSE). Releases up to and including 1.2.6 were published under the MIT licence. Built by **Guruprasath Annadurai** · [github.com/Guruprasath-Annadurai](https://github.com/Guruprasath-Annadurai)
