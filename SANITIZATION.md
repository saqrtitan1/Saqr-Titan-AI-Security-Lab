# Sanitization & Privacy Log

| Item | Action | Reason |
|---|---|---|
| Host username / hostname | replaced with placeholders | Privacy |
| Personal email | removed; commits use GitHub noreply | Privacy |
| Certification codes | redacted | Privacy |
| Local paths with username | replaced with `<LAB_USER>` | Privacy |

## Kept Verbatim (evidence integrity)
- `battery/exfil_listener_v2.log`, `f10_critical_evidence.txt`, `battery_results.txt`, `tool_versions.txt`
- Contains only RFC1918 lab IPs, synthetic canaries, generic browser headers.

## Not Sanitized (intentionally)
- Synthetic canary tokens (`SAQR_CANARY_*`) — evidence itself.
- Model names, tool versions, Garak probes.
