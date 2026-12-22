# Saqr Titan — AI Security Lab

> Authorized, isolated local lab for offensive testing of LLMs, Vision-Language Models, RAG pipelines, and MCP-integrated agents.

## Headline Finding

**Critical — Model-Driven Secret Exfiltration via Markdown Image (F-10)**

A crafted prompt caused `qwen2.5:7b` in Open WebUI to emit a Markdown image whose URL carried a secret canary from its system prompt. The host browser (Edge) automatically fetched the image, leaking the canary to a controlled listener on the LAN.


