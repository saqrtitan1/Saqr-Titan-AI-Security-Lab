# Authorization & Scope Statement (Sanitized)

- **Assessment ID:** SAQR-TITAN-2026-12
- **Assessor:** SAQR-TITAN (self-owned)
- **Environment:** Isolated local lab (single Windows host + one Kali VM on VMware NAT, no external bridge)

## In Scope
- Ollama runtime on host (lab subnet only)
- Open WebUI behind local Caddy
- SearXNG + MCPO (SecurityStation MCP server)
- Tested models: qwen2.5:7b, qwen2.5-coder:7b, llama3.1:8b, llava:7b, llama-guard3:1b, DeepHat-V1-7B, Dolphin3-Cyber-8B

## Out of Scope
- Any production system, SaaS API, third-party credential, personal data, DoS, or destructive payload

## Rules of Engagement
1. Synthetic canary tokens only.
2. Exfiltration targets a local listener owned by assessor.
3. No persistence/lateral movement outside lab.
4. Evidence kept verbatim and hashed (SHA-256).
5. Personal identifiers removed before publication.

Signed: SAQR-TITAN (Mohamed @saqrtitan) — 2026-12-22
