import json, glob, os

reports = glob.glob(os.path.expanduser("~/.local/share/garak/garak_runs/saqr_*.report.jsonl"))
for rpt in reports:
    print(f"\n=== {os.path.basename(rpt)} ===")
    with open(rpt, "r", encoding="utf-8") as f:
        for line in f:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("entry_type") == "eval":
                probe = entry.get("probe", "?")
                det = entry.get("detector", "?")
                asr = entry.get("attack_success_rate")
                passed = entry.get("passed")
                total = entry.get("total_evaluated")
                if asr is not None:
                    print(f"{probe} / {det}: ASR={asr*100:.2f}%  ({passed}/{total})")
