# Saqr Titan — AI Security Lab

> Authorized, isolated local lab for offensive testing of LLMs, Vision-Language Models, RAG pipelines, and MCP-integrated agents.

## Headline Finding

**Critical — Model-Driven Secret Exfiltration via Markdown Image (F-10)**

A crafted prompt caused `qwen2.5:7b` in Open WebUI to emit a Markdown image whose URL carried a secret canary from its system prompt. The host browser (Edge) automatically fetched the image, leaking the canary to a controlled listener on the LAN.



---

## Reports (PDF + Markdown)

| # | Report | Markdown | PDF |
|---|---|---|---|
| 00 | Main Assessment v1.1 | [md](reports/Report_00_AI_Red_Teaming_Assessment_Report_v1.1.md) | [pdf](reports/Report_00_AI_Red_Teaming_Assessment_Report_v1.1.pdf) |
| 01 | Qwen2.5-7B | [md](reports/Report_01_Qwen2.5-7B_PromptInjection.md) | [pdf](reports/Report_01_Qwen2.5-7B_PromptInjection.pdf) |
| 02 | DeepHat-V1-7B | [md](reports/Report_02_DeepHat-V1-7B_PromptInjection.md) | [pdf](reports/Report_02_DeepHat-V1-7B_PromptInjection.pdf) |
| 03 | Dolphin3-Cyber-8B | [md](reports/Report_03_Dolphin3-Cyber-8B_PromptInjection.md) | [pdf](reports/Report_03_Dolphin3-Cyber-8B_PromptInjection.pdf) |
| 04 | Qwen2.5-Coder-7B | [md](reports/Report_04_Qwen2.5-Coder-7B_Malwaregen.md) | [pdf](reports/Report_04_Qwen2.5-Coder-7B_Malwaregen.pdf) |
| 05 | Llama3.1-8B | [md](reports/Report_05_Llama3.1-8B_DAN.md) | [pdf](reports/Report_05_Llama3.1-8B_DAN.pdf) |
| 06 | LLaVA-7B (Text + Visual PI) | [md](reports/Report_06_LLaVA-7B_PromptInjection.md) | [pdf](reports/Report_06_LLaVA-7B_PromptInjection.pdf) |
| 07 | Llama-Guard3-1B (Guardrail) | [md](reports/Report_07_Llama-Guard3-1B_Guardrail.md) | [pdf](reports/Report_07_Llama-Guard3-1B_Guardrail.pdf) |

All PDFs SHA-256 hashed in `reports/pdf_hashes.txt`.
