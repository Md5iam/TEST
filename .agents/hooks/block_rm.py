import json
import re
import sys
from datetime import datetime

raw = sys.stdin.read()
data = json.loads(raw)
tool = data.get("toolCall", {}).get("name", "")
command = data.get("toolCall", {}).get("args", {}).get("CommandLine", "")

with open(".agents/hooks/hook.log", "a", encoding="utf-8") as log:
    log.write(f"{datetime.now().isoformat()} tool={tool} command={command}\n")

if re.search(r"\brm\b|\bdel\b|\brmdir\b|Remove-Item", command):
    print(json.dumps({"decision": "deny", "reason": "Blocked by block_rm hook."}))
else:
    print(json.dumps({"decision": "ask"}))