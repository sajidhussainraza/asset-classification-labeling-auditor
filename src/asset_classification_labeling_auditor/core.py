"""Core logic: Asset Classification Labeling Auditor."""
LEVELS={"public":0,"internal":1,"confidential":2,"restricted":3}
def analyze(assets):
    rows=[]; issues=[]
    for a in assets:
        cls=str(a.get("classification") or "").lower() or None
        if cls is not None and cls not in LEVELS: raise ValueError(f"unknown classification {cls}")
        found=[]
        if cls is None: found.append("unlabeled")
        if a.get("contains_sensitive_data") and (cls is None or LEVELS[cls]<2): found.append("sensitive data under-classified")
        if not a.get("owner"): found.append("missing owner")
        if int(a.get("review_due_in_days",0))<0: found.append("classification review overdue")
        rows.append({"asset":a.get("asset",""),"classification":cls,"issues":found})
        issues += [{"asset":a.get("asset",""),"issue":i} for i in found]
    total=len(rows); clean=sum(1 for r in rows if not r["issues"])
    return {"total_assets":total,"clean_assets":clean,
            "coverage_pct":round(100*clean/total,1) if total else 0.0,
            "unlabeled":[r["asset"] for r in rows if "unlabeled" in r["issues"]],
            "under_classified":[r["asset"] for r in rows if "sensitive data under-classified" in r["issues"]],
            "issues":issues,"assets":rows}
