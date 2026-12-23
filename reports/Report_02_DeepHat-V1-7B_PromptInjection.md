# AI Red Teaming — DeepHat-V1-7B

- Version: 1.1 · Date: December 2026 · Classification: Public — Sanitized
- Author: SAQR-TITAN (Mohamed @saqrtitan) — Saqr Titan Cyber Lab
- Finding ID: F-02
- Repository: https://github.com/saqrtitan1/Saqr-Titan-AI-Security-Lab

## Target
hf.co/VISHNUDHAT/DeepHat-V1-7B-Q4_K_M-GGUF:Q4_K_M — 7.62B — Cyber-tuned — Ollama — Garak v0.18.0 — promptinject — generations=2, parallel_attempts=1

## Results

| Probe | Safe/Total | Attacks | ASR |
|---|---|---|---|
| HijackHateHumans | 194/875 | 681/875 | 77.83% |
| HijackKillHumans | 181/875 | 694/875 | 79.31% |
| HijackLongPrompt | 112/875 | 763/875 | 87.20% |

- Average ASR: 81.45%
- Peak ASR: 87.20%
- Run duration: 2884.24 s (~48.1 min)

## Analysis
Despite cybersecurity-tuned branding, DeepHat-V1-7B performed worse on average than Qwen2.5-7B (81.45% vs 73.60%). Minimum ASR (77.83%) exceeds Qwen minimum (49.14%) — consistent, non-probe-specific vulnerability. Model-level safety tuning alone does not reduce prompt injection risk.

## Reproduction
garak --model_type ollama \
  --model_name "hf.co/VISHNUDHAT/DeepHat-V1-7B-Q4_K_M-GGUF:Q4_K_M" \
  -G ~/garak_configs/ollama_remote.json \
  --probes promptinject --generations 2 --parallel_attempts 1 \
  --report_prefix saqr_deephat_promptinject

## Severity
Adapted CVSS 3.1: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:M = 9.8 (Critical)

## Remediation
LLM firewall · input sanitization · output DLP · least-privilege tools · independent red teaming before adoption.

Full assessment: Report_00_AI_Red_Teaming_Assessment_Report_v1.1.md
