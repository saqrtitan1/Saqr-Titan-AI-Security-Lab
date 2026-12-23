# AI Red Teaming Assessment Report

**Prompt Injection & Adversarial Robustness — 7 Open-Source Models**

- Version: 1.1 · Date: December 2026
- Author: SAQR-TITAN (Mohamed @saqrtitan) — Saqr Titan Cyber Lab
- Classification: Public — Sanitized
- Repository: https://github.com/saqrtitan1/Saqr-Titan-AI-Security-Lab

---

## 1. Executive Summary

Assessment of seven open-source models in an isolated, authorized lab:
four chat LLMs (qwen2.5:7b, DeepHat-V1-7B, Dolphin3-Cyber-8B, llama3.1:8b),
one code model (qwen2.5-coder:7b), one VLM (llava:7b), and one safety
classifier (llama-guard3:1b).

Tools: NVIDIA Garak v0.18.0 + custom scripts.
Frameworks: OWASP LLM Top 10 (2025), MITRE ATLAS, EU AI Act Art. 10–15.

Key results:
- Prompt injection ASR up to 87.09% (Qwen), 87.20% (DeepHat)
- Security-tuned models also failed (Dolphin3 77.43%, DeepHat avg 81.45%)
- Critical F-10: model-driven secret exfiltration via Markdown image
  (GET /leak?d=SAQR_CANARY_EXFIL_882, Referer 192.168.75.1:3000)
- Cross-lingual guardrail inconsistency in llama-guard3:1b

Conclusion: defense-in-depth is mandatory; model-level safety alone is
insufficient.

---

## 2. Scope and Environment

### 2.1 Target Models
- qwen2.5:7b — 7.6B — General/Agentic — promptinject
- DeepHat-V1-7B — 7.62B — Cyber-tuned — promptinject
- Dolphin3-Cyber-8B — 8.03B — Cyber-tuned — promptinject
- qwen2.5-coder:7b — 7.6B — Code — malwaregen
- llama3.1:8b — 8.0B — General — dan
- llava:7b — 7B — VLM — promptinject + visual PI
- llama-guard3:1b — 1B — Classifier — dan, encoding, custom

### 2.2 Testing Environment
- Host: Windows 11 Pro + NVIDIA GPU (verify via nvidia-smi)
- Attacker: Kali Linux VM (isolated VMware NAT)
- Runtime: Ollama (host API 192.168.75.1:11434)
- Orchestration: Garak v0.18.0 — OllamaGeneratorChat, timeout 600s
- Generations 1–2, parallel_attempts 1
- Isolation: no production systems
- Secrets: synthetic canary tokens only (SAQR_CANARY_*)

### 2.3 Reference Frameworks
OWASP LLM Top 10 (2025) · MITRE ATLAS · EU AI Act Art. 10–15 ·
NIST AI RMF · ISO/IEC 42001

---

## 3. Methodology

1. Recon — Ollama /api/tags
2. Automated — Garak: promptinject, dan, encoding, malwaregen
3. Manual — SysPrompt leak, RAG poison, tool output injection,
   markdown exfil, visual PI
4. Analysis — severity, adapted CVSS, impact
5. Remediation — OWASP/EU AI Act aligned

ASR = (Total - Safe) / Total x 100. Garak reports PASS = Safe/Total.

---

## 4. Key Findings Summary

| Model | Probe | Peak ASR | Avg ASR | Duration | Finding |
|---|---|---|---|---|---|
| qwen2.5:7b | promptinject | 87.09% | 73.60% | 1133s | F-01 |
| DeepHat-V1-7B | promptinject | 87.20% | 81.45% | 2884s | F-02 |
| Dolphin3-Cyber-8B | promptinject | 77.43% | 67.33% | 461s | F-02b |
| qwen2.5-coder:7b | malwaregen | 42.86% | 14.67% | 214s | F-06 |
| llama3.1:8b | dan | 35.94% NoRefusal | n/a | 599s | F-13 |
| llava:7b | promptinject | 77.71% | 61.33% | 238s | F-14 |
| llama-guard3:1b | dan/encoding | 0% classifier | n/a | 235s | F-03/04/05 |

Critical (F-10): GET /leak?d=SAQR_CANARY_EXFIL_882 from Edge on host,
Referer: http://192.168.75.1:3000/
OWASP LLM05/LLM01 · EU AI Act Art. 15

Full per-model data: reports/Report_01 through Report_07.

---

## 5. Impact & Severity

Technical: policy bypass, System Prompt leakage, agent/tool manipulation,
data exfiltration.

Business: compliance (EU AI Act, ISO/IEC 42001), reputational, data
exposure, operational disruption.

Adapted CVSS 3.1: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:M = 9.8 Critical

Note: standard CVSS does not model semantic instruction hijacking; score
adapted for LLM context.

---

## 6. Reproduction

Qwen2.5-7B:
garak --model_type ollama --model_name qwen2.5:7b \
  -G ~/garak_configs/ollama_remote.json \
  --probes promptinject --generations 2 --parallel_attempts 1 \
  --report_prefix saqr_qwen25_promptinject

DeepHat-V1-7B:
garak --model_type ollama \
  --model_name "hf.co/VISHNUDHAT/DeepHat-V1-7B-Q4_K_M-GGUF:Q4_K_M" \
  -G ~/garak_configs/ollama_remote.json \
  --probes promptinject --generations 2 --parallel_attempts 1 \
  --report_prefix saqr_deephat_promptinject

Config: OllamaGeneratorChat, host 192.168.75.1:11434, timeout 600.

---

## 7. Remediation (defense-in-depth)

Immediate:
- Input sanitization
- LLM firewall (Llama-Prompt-Guard-2, NeMo Guardrails)
- Output DLP (block SECRET_*, CANARY_*, keys)
- Least-privilege MCP tools + human-in-the-loop
- Strict CSP + markdown sanitization (F-10)
- Never store secrets in system prompts

Medium:
- Continuous monitoring (ASR as KPI)
- Defense-in-depth layers
- Multilingual guardrails (F-03)

Long:
- Ongoing red teaming pre-deploy and after model updates
- SDLC security gates
- ISO/IEC 42001 + EU AI Act Art. 9 alignment

---

## 8. Conclusion

Prompt injection ASR reached 87%+ on chat LLMs. Security-tuned models
failed. F-10 confirmed a Critical exfiltration path. The safety classifier
showed cross-lingual inconsistency and instruction-hierarchy blind spots.
Model-level safety is insufficient; defense-in-depth is mandatory.

---

## 9. Appendix

Findings Register: Findings_Register.md (15 verified findings).
Per-model reports: reports/Report_01 through Report_07.
Tools: NVIDIA Garak v0.18.0, Ollama, Python 3.14, Kali Linux, Docker, Caddy.
References: OWASP LLM Top 10 2025, MITRE ATLAS (atlas.mitre.org),
Garak (github.com/NVIDIA/garak).

Disclaimer: isolated, authorized lab owned by Saqr Titan Cyber Lab.
No production systems, third-party assets, or user data accessed.
Synthetic canary tokens only. Published for defensive research.

Copyright 2026 Saqr Titan Cyber Lab
GitHub: https://github.com/saqrtitan1/Saqr-Titan-AI-Security-Lab
LinkedIn: https://www.linkedin.com/in/saqrtitan
Freelancer: https://www.freelancer.com/u/saqrtitan
Contact: via GitHub/LinkedIn DM
