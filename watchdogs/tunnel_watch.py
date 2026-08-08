#!/usr/bin/env python3
from pathlib import Path
import json,re,time
from datetime import datetime,timezone
BUS=Path.home()/"omega_workspace"/"omega-nexus-bus"
STATE=BUS/"bus"/"state"/"tunnel.json"
LOG=Path.home()/".omega"/"nexus"/"logs"/"tunnel.out"
URL_RE=re.compile(r"https://[a-z0-9-]+\.trycloudflare\.com")
def current():
    if not LOG.exists(): return None
    xs=URL_RE.findall(LOG.read_text(errors="ignore"))
    return xs[-1] if xs else None
def main():
    last=None
    print("tunnel_watch start")
    while True:
        u=current()
        if u and u!=last:
            STATE.parent.mkdir(parents=True,exist_ok=True)
            STATE.write_text(json.dumps({"url":u,"updated_at":datetime.now(timezone.utc).isoformat()},indent=2))
            print("updated",u); last=u
        time.sleep(5)
if __name__=="__main__": main()
