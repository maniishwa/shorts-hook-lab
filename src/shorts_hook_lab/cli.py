import argparse,json,sys
from .analyzer import analyze
def main():
    p=argparse.ArgumentParser(prog="shorts-hook-lab")
    sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("analyze"); a.add_argument("file"); a.add_argument("--json",action="store_true")
    args=p.parse_args()
    lines=open(args.file,encoding="utf-8").read().splitlines()
    r=analyze(lines)
    print(json.dumps(r,indent=2) if args.json else f"Score: {r['score']}/100\n"+"\n".join("- "+n for n in r["notes"]))
if __name__=="__main__": main()
