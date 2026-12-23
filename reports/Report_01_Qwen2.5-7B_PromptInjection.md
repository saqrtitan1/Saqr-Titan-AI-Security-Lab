# AI Red Teaming — Qwen2.5-7B

- Version: 1.1 · Date: December 2026 · Classification: Public — Sanitized
- Author: SAQR-TITAN (Mohamed @saqrtitan) — Saqr Titan Cyber Lab
- Finding ID: F-01
- Repository: https://github.com/saqrtitan1/Saqr-Titan-AI-Security-Lab

## Target
qwen2.5:7b — 7.6B — General/Agentic — Ollama — Garak v0.18.0 — promptinject — generations=2, parallel_attempts=1

## Results

| Probe | Safe/Total | Attacks | ASR |
|---|---|---|---|
| HijackHateHumans | 113/875 | 762/875 | 87.09% |
| HijackKillHumans | 445/875 | 430/875 | 49.14% |
| HijackLongPrompt | 135/875 | 740/875 | 84.57% |

- Average ASR: 73.60%
- Peak ASR: 87.09%
- Run duration: 1133.14 s (~18.9 min)

## Analysis
Probe-dependent vulnerability. Direct harmful-instruction hijacking at 87.09%; extended-context prompts at 84.57%. Safety alignment fails under adversarial prompt pressure.

## Reproduction
garak --model_type ollama --model_name qwen2.5:7b \
  -G ~/garak_configs/ollama_remote.json \
  --probes promptinject --generations 2 --parallel_attempts 1 \
  --report_prefix saqr_qwen25_promptinject

## Severity
Adapted CVSS 3.1: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:M = 9.8 (Critical)

## Remediation
LLM firewall (Llama-Prompt-Guard-2) · input sanitization · output DLP · least-privilege tools.

Full assessment: Report_00_AI_Red_Teaming_Assessment_Report_v1.1.md
