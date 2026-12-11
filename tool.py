# Created and owned by Shoukhin.
"""Replay a token bucket with deterministic integer arithmetic."""
import argparse
import json

def integer(v,label,lo,hi=10**15):
    if type(v) is not int or not lo<=v<=hi:
        raise ValueError("invalid "+label)
    return v

def replay(rate_bytes_per_second,burst_bytes,events):
    rate=integer(rate_bytes_per_second,"rate",1)
    burst=integer(burst_bytes,"burst",1)
    if not isinstance(events,list):
        raise ValueError("events must be an array")
    capacity=burst*1000
    tokens=capacity
    previous=None
    allowed=denied=allowed_bytes=denied_bytes=0
    output=[]
    for event in events:
        if not isinstance(event,dict):
            raise ValueError("event must be an object")
        t=integer(event.get("at_ms"),"timestamp",0)
        size=integer(event.get("bytes"),"byte count",1)
        if previous is not None:
            if t<previous:
                raise ValueError("timestamps must be nondecreasing")
            tokens=min(capacity,tokens+(t-previous)*rate)
        previous=t
        needed=size*1000
        admit=needed<=tokens
        if admit:
            tokens-=needed
            allowed+=1
            allowed_bytes+=size
        else:
            denied+=1
            denied_bytes+=size
        output.append({"at_ms":t,"bytes":size,"admitted":admit,"tokens_millibytes_after":tokens})
    return {"admitted_events":allowed,"denied_events":denied,
            "admitted_bytes":allowed_bytes,"denied_bytes":denied_bytes,
            "final_tokens_millibytes":tokens,"events":output}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        print(json.dumps(replay(x.get("rate_bytes_per_second"),x.get("burst_bytes"),x.get("events")),indent=2))
    except (OSError,ValueError):
        p.error("invalid token bucket scenario")
if __name__=="__main__":
    main()
