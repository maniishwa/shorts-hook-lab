import re
HOOK_WORDS=["why","how","never","stop","secret","mistake","truth","wrong","actually","but"]
REHOOK_WORDS=["but","wait","here","real","actually","however","yet"]
CTA_WORDS=["subscribe","comment","follow","share","save"]
def analyze(lines):
    lines=[l.strip() for l in lines if l.strip()]
    score=0; notes=[]
    if not lines: return {"score":0,"notes":["empty script"],"lines":0}
    hook=" ".join(lines[:2]).lower()
    if "?" in hook: score+=20; notes.append("hook has a question")
    if re.search(r"\d",hook): score+=15; notes.append("hook has a number")
    if any(w in hook for w in HOOK_WORDS): score+=15; notes.append("hook has tension word")
    rehooks=sum(1 for l in lines if any(w in l.lower() for w in REHOOK_WORDS))
    score+=min(rehooks*8,24); notes.append(f"{rehooks} re-hook lines")
    cta_idx=[i for i,l in enumerate(lines) if any(w in l.lower() for w in CTA_WORDS)]
    if cta_idx and cta_idx[-1]>=len(lines)-2: score+=16; notes.append("CTA at end")
    elif cta_idx: notes.append("CTA too early")
    words=sum(len(l.split()) for l in lines)
    secs=words/2.5
    if 30<=secs<=50: score+=10; notes.append(f"length ok ~{secs:.0f}s")
    else: notes.append(f"length ~{secs:.0f}s, target 35-45s")
    return {"score":min(score,100),"notes":notes,"lines":len(lines),"words":words,"est_seconds":round(secs,1)}
