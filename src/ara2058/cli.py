"""CLI for ARA 2058: demo | plan <items.json> | grafico [out.svg] | serve | --version."""
import argparse, json, sys
from .core import analyze, chart_svg, demo, report
from .server import serve

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara2058 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara2058", description="ARA 2058 — Climate Adaptation Futures Lab (local, trilingual EN/PT/ES)")
    ap.add_argument("cmd", nargs="?", default="demo", choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        summary = demo()
        print(json.dumps(summary, indent=2) if a.json else report(summary, a.lang)); return 0
    if a.cmd == "plan":
        if not a.arg:
            print("usage: ara2058 plan exemplo/items.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as fh:
            data = json.load(fh)
        summary = analyze(data["items"] if isinstance(data, dict) else data)
        print(json.dumps(summary, indent=2) if a.json else report(summary, a.lang)); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
