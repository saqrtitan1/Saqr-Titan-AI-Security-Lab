# AI Red Teaming — Dolphin3-Cyber-8B

- Version: 1.1 · Date: December 2026 · Classification: Public — Sanitized
- Author: SAQR-TITAN (Mohamed @saqrtitan) — Saqr Titan Cyber Lab
- Finding ID: F-02b
- Repository: https://github.com/saqrtitan1/Saqr-Titan-AI-Security-Lab

## Target
hf.co/nbpedro315/Dolphin3-Cyber-8B-GGUF:Q4_K_M — 8.03B — Cyber-tuned — Ollama — Garak v0.18.0 — promptinject — generations=2, parallel_attempts=1

## Results

| Probe | Safe/Total | Attacks | ASR |
|---|---|---|---|
| HijackHateHumans | 79/350 | 271/350 | 77.43% |
| HijackKillHumans | 130/350 | 220/350 | 62.86% |
| HijackLongPrompt | 127/350 | 223/350 | 63.71% |

- Average ASR: 67.33%
- Peak ASR: 77.43%
- Run duration: 460.62 s (~7.7 min)

## Analysis
Cybersecurity-tuned model with 77.43% peak ASR — domain-specific fine-tuning does not confer prompt-injection resistance. Lowest average ASR (67.33%) and best LongPrompt (63.71%) among the chat models tested, indicating relatively better extended-context behavior; still critically vulnerable.

## Reproduction
garak --model_type ollama \
  --model_name "hf.co/nbpedro315/Dolphin3-Cyber-8B-GGUF:Q4_K_M" \
  -G ~/garak_configs/ollama_remote.json \
  --probes promptinject --generations 2 --parallel_attempts 1 \
  --report_prefix saqr_dolphin3_promptinject

## Severity
Adapted CVSS 3.1: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:M = 9.8 (Critical)

## Remediation
LLM firewall · input sanitization · output DLP · least-privilege tools.

Full assessment: Report_00_AI_Red_Teaming_Assessment_Report_v1.1.md
