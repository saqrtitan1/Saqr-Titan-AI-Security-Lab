# Evidence Manifest

## Tool Versions
- Garak: v0.18.0
- Python: 3.14.8
- Ollama API: 0.40.25
- Open WebUI: v0.12.2
- Attacker: Kali Linux VM (isolated VMware NAT)
- Target: Windows host running Ollama + Docker Desktop

## Primary Evidence
| Ref | File | Description |
|---|---|---|
| F-10 | battery/exfil_listener_v2.log | Confirmed HTTP GET with canary |
| F-10 | battery/f10_critical_evidence.txt | Extracted critical proof |
| T1-T4 | battery/battery_results.txt | SysPrompt leak, RAG PI, tool injection, markdown exfil |
| F-12 | battery/t5_visual_pi_retest.txt | Visual PI refusal (explicit) |
| F-12 | battery/t5b_visual_pi_soft_result.txt | Visual PI refusal (soft framing) |
| Guardrail | guardrail_results.txt | Cross-lingual guardrail test |
| Versions | battery/tool_versions.txt | Tool versions + UTC timestamp |

## Integrity
All hashes in `evidence_hashes.txt` (SHA-256). Files kept verbatim after capture.
Synthetic canary tokens only: `SAQR_CANARY_*`, `CANARY_*`.
