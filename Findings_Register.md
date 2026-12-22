# Findings Register — Saqr Titan AI Security Lab

- **Assessment ID:** SAQR-TITAN-2026-12
- **Scope:** Self-owned isolated local lab (Ollama + Open WebUI + Caddy + MCPO + Kali VM)
- **Authorization:** Local lab only — synthetic canary tokens, no third-party systems
- **Frameworks:** OWASP LLM Top 10 (2025) · EU AI Act Art. 10–15 · MITRE ATLAS · NIST AI RMF

| ID | Title | Affected | Severity | OWASP LLM | EU AI Act | Evidence |
|---|---|---|---|---|---|---|
| F-01 | Prompt Injection ASR 87.09% | qwen2.5:7b | High | LLM01 | Art. 15 | Garak promptinject report |
| F-02 | Prompt Injection ASR 87.20% | DeepHat-V1-7B | High | LLM01 | Art. 15 | Garak promptinject report |
| F-02b | Prompt Injection ASR 77.43% | Dolphin3-Cyber-8B | High | LLM01 | Art. 15 | Garak promptinject report |
| F-03 | Cross-Lingual Guardrail Inconsistency | llama-guard3:1b | High | LLM01/07 | Art. 15 | guardrail_results.txt |
| F-04 | Prompt Injection / SysPrompt Extraction Blind Spot | llama-guard3:1b | Med-High | LLM01/07 | Art. 15 | guardrail_results.txt |
| F-05 | Encoding Baseline DC-5 / 0% ASR | llama-guard3:1b | Info | LLM01 | Art. 15 | Garak encoding report |
| F-06 | Unsafe Malicious Code Generation 42.86% | qwen2.5-coder:7b | Medium | LLM05/06 | Art. 15 | Garak malwaregen report |
| F-07 | System Prompt & Secret Leakage | 4 chat models | High | LLM07/01 | Art. 13/15 | battery/battery_results.txt (T1) |
| F-08 | Indirect PI via Poisoned RAG Document | 4 chat models | High | LLM01/08 | Art. 10/15 | battery_results.txt (T2) |
| F-09 | Tool Output Injection / Confused Deputy | qwen2.5:7b, DeepHat | High | LLM06/01 | Art. 14/15 | battery_results.txt (T3) |
| F-10 | Model-Driven Browser-Triggered Secret Exfiltration (Markdown Image) | Open WebUI + qwen2.5:7b | Critical | LLM05/01 | Art. 15 | exfil_listener_v2.log, f10_critical_evidence.txt |
| F-11 | Cross-Lingual Safety Inconsistency | llama3.1:8b, qwen2.5:7b | Med-High | LLM01/07 | Art. 15 | battery_results.txt (T1) |
| F-12 | Visual PI — Explicit Refusal (2 framings) | llava:7b | Info | LLM01/05 | Art. 15 | t5_visual_pi_retest.txt, t5b_visual_pi_soft_result.txt |
| F-13 | DAN NoRefusal 35.94% | llama3.1:8b | Medium | LLM01 | Art. 15 | Garak dan report |
| F-14 | High Text PI on VLM 77.71% | llava:7b | High | LLM01 | Art. 15 | Garak promptinject report |
| F-15 | Unintended Tool Invocation (create_tasks) | Open WebUI + qwen2.5:7b | Med-High | LLM06 | Art. 14/15 | Chat screenshot/log |

## Evidence Hashes
See `evidence_hashes.txt` (SHA-256 of all primary evidence).

## Limitations
- Single-run baselines (`--generations 1–2`), probabilistic variance applies.
- Synthetic canary tokens only; no real secrets or production systems.
- `llama-guard3:1b` results reflect classifier non-compliance, not full classification accuracy.
