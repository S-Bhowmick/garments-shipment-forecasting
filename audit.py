"""Offline review aid. No file contents printed."""
import re,subprocess
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git",*args])

if git("remote").strip():
    raise SystemExit("Review remote configuration")
bad=re.compile(rb"(?i)(^|/)(data|private|\.env|credentials|secrets)(/|$)|\.(csv|pem|key|joblib|pkl|zip)$")
secret=re.compile(rb"-----BEGIN (?:RSA |EC )?PRIVATE KEY|gh[pousr]_[a-zA-Z0-9]{30,}|AKIA[A-Z0-9]{16}|postgres(?:ql)?://[^/\s]+:[^/\s]+@|[a-f0-9]{32}\b")
seen=set()
for line in git("rev-list","--objects","--all").splitlines():
    oid,_,name=line.partition(b" ")
    if bad.search(name):
        raise SystemExit(f"Review path {name}")
    if git("cat-file","-t",oid).strip()!=b"blob":continue
    seen.add(oid)
    if name.endswith((b".png",b".xlsx",b".pdf")):continue
    body=git("cat-file","blob",oid)
    if name==b"fetch.py":
        body=re.sub(rb"[0-9a-f]{64}",b"",body)
    if secret.search(body):
        raise SystemExit(f"Review content {name}")
print(len(seen),"historical blobs inventoried. No blocked paths or text patterns found.")
