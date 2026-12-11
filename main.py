from __future__ import annotations
import argparse, json, re
from pathlib import Path
from ai_client import complete
ACTION=re.compile(r"(?i)\b(action|will|need to|follow up|send|prepare|review|schedule|share|update|confirm)\b")
DECISION=re.compile(r"(?i)\b(decided|agreed|decision|approved|we will proceed)\b")
DATE=re.compile(r"\b(?:20\d{2}-\d{2}-\d{2}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2})\b",re.I)
def extract_minutes(transcript: str) -> dict:
    actions=[]; decisions=[]
    for line in transcript.splitlines():
        clean=line.strip(" -\t")
        if not clean: continue
        if ACTION.search(clean):
            owner=None; m=re.match(r"^([A-Z][a-zA-Z]+)\s*:",clean)
            if m: owner=m.group(1)
            dates=DATE.findall(clean)
            actions.append({"text":clean,"owner":owner,"due_date":dates[0] if dates else None,"status":"open"})
        if DECISION.search(clean): decisions.append(clean)
    return {"action_items":actions,"decisions":decisions,"action_count":len(actions)}
def summarize(transcript: str) -> str:
    return complete("Create concise meeting minutes with Summary, Decisions, Action items (owner and due date only when stated), and Open questions. Do not invent missing owners or dates.\n\nTRANSCRIPT:\n"+transcript, "You are an accurate meeting secretary. Only use information in the transcript.")
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); e=s.add_parser("extract"); e.add_argument("file"); q=s.add_parser("summarize"); q.add_argument("file"); q.add_argument("--ai",action="store_true"); a=p.parse_args(); text=Path(a.file).read_text()
    if a.cmd=="extract": print(json.dumps(extract_minutes(text),indent=2))
    else:
        if not a.ai: p.error("Use --ai to generate summary")
        print(summarize(text))
if __name__=="__main__": main()
