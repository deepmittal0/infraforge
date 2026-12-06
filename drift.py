import argparse
import json
def compare(desired: dict[str,int], observed: dict[str,int]) -> list[dict]:
    if any(not isinstance(v,int) or v<0 for v in [*desired.values(),*observed.values()]): raise ValueError("Replica counts must be non-negative integers")
    return [{"service":s,"desired":desired.get(s,0),"observed":observed.get(s,0),"delta":observed.get(s,0)-desired.get(s,0)} for s in sorted(desired.keys()|observed.keys())]
def main():
    p=argparse.ArgumentParser();p.add_argument("--desired",default='{"web":3}');p.add_argument("--observed",default='{"web":2}')
    a=p.parse_args();print(json.dumps(compare(json.loads(a.desired),json.loads(a.observed)),indent=2))
if __name__=="__main__": main()
