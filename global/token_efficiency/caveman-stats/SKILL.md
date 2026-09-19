---
id: "caveman-stats"
name: "Caveman Token Usage & Efficiency Statistics"
framework: "general"
version: "1.0.0"
triggers:
  dependency_contains: ["core"]
  file_patterns: ["**/*"]
conflicts_with: []
tokens_budget: 350
---

# Caveman Token Usage & Efficiency Statistics

Real-time token tracking and savings metrics for caveman communication modes.

## Capabilities & Usage
- Trigger on `/caveman-stats` or "caveman stats" to display current session token usage.
- Computes measured token reductions against baseline natural language prompt / response pairs.
- Injects statistical summaries directly from the session tracker hook without AI estimation overhead.

## Reporting Metrics
- **Input Tokens**: Raw context tokens consumed across user prompts and tool outputs.
- **Output Tokens**: Generated response tokens in caveman-compressed format.
- **Token Savings**: Percentage savings (typically 60-70%) compared to standard conversational verbose mode.
- **Session Duration & Turns**: Total active turns and average tokens consumed per turn.
