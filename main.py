#!/usr/bin/env python3
"""Thin-lens depth-of-field calculator. All distances are millimetres."""
import argparse,json,math,sys
def calculate(focal_mm,f_number,focus_mm,coc_mm):
    if min(focal_mm,f_number,focus_mm,coc_mm)<=0: raise ValueError("all inputs must be positive")
    if focus_mm<=focal_mm: raise ValueError("focus distance must be greater than focal length")
    h=(focal_mm*focal_mm)/(f_number*coc_mm)+focal_mm
    near=(h*focus_mm)/(h+(focus_mm-focal_mm))
    denom=h-(focus_mm-focal_mm)
    far=math.inf if denom<=0 else (h*focus_mm)/denom
    return {"hyperfocal_mm":h,"near_mm":near,"far_mm":far,"dof_mm":math.inf if math.isinf(far) else far-near}
def main(argv=None):
    p=argparse.ArgumentParser(description="Calculate depth of field; distances are in millimetres.")
    p.add_argument("focal_mm",type=float); p.add_argument("f_number",type=float); p.add_argument("focus_mm",type=float); p.add_argument("coc_mm",type=float); p.add_argument("--json",action="store_true"); a=p.parse_args(argv)
    try: r=calculate(a.focal_mm,a.f_number,a.focus_mm,a.coc_mm)
    except ValueError as e: print(f"error: {e}",file=sys.stderr); return 2
    if a.json: print(json.dumps(r,allow_nan=False,indent=2) if all(math.isfinite(v) for v in r.values()) else json.dumps({k:(v if math.isfinite(v) else "infinity") for k,v in r.items()},indent=2))
    else:
        for k,v in r.items(): print(f"{k.replace('_',' ').title():18} {'infinity' if math.isinf(v) else f'{v/1000:.3f} m'}")
    return 0
if __name__=="__main__": raise SystemExit(main())
