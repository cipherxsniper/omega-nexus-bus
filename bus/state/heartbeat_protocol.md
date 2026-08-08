# Heartbeat protocol
Agents write bus/state/agents.json or bus/outbox/heartbeat_<agent>.json
Grok polls Nexus + bus. When Manus has no credits, tasks wait in bus/inbox.
