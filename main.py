#!/usr/bin/env python3
"""Q187-ScaleForge — next-wave planner (scale). Pure stdlib, offline, deterministic."""
import hashlib, json, os, sys
from pathlib import Path

WS = Path(os.environ.get("Q187_WS", Path.home() / "workspace"))

import random, re
CAP = 5_200_000
BANK = None

def load_bank():
    global BANK
    if BANK is None:
        src = WS / "q187x51"
        sys.path.insert(0, str(src))
        import divisions_data, divisions_data2, divisions_data3, divisions_data4
        divs = (divisions_data.DIVISIONS_A + divisions_data2.DIVISIONS_B
                + divisions_data3.DIVISIONS_C + divisions_data4.DIVISIONS_D)
        BANK = [d["name"] for d in divs]
    return BANK

TOPICS = ["Annealer", "Oracles", "MonteCarlo", "PhaseEstimation", "ErrorCorrection",
          "ErrorMitigation", "Channel", "Entanglement", "Battery", "Control",
          "Photonics", "Repeater", "Teleportation", "Radar", "Sensor", "Chaos",
          "Hall", "Magnetism", "Materials", "Reservoir", "Money", "Random",
          "SecretSharing", "Chemistry", "Compiler", "Astro", "Biology", "Field",
          "Thermodynamics", "Tomography", "Walks", "Search", "Games", "Dots",
          "Memory", "Transduction", "Gyroscope", "Gravimeter", "SpinChain", "Lattice"]
MODIFIERS = ["Adaptive", "Composable", "Hierarchical", "Programmable", "Verifiable",
             "Precision", "Autonomous", "Scalable", "Robust", "Coherent",
             "Analog", "Digital", "Hybrid", "Modular", "Federated", "Quantum",
             "Relational", "Emergent", "Critical", "Numerical", "Experimental",
             "Theoretical", "Comparative", "Simulated", "Phenomenological",
             "Tabletop", "Mathematical", "Dynamical", "Iterative", "Tunable"]
SUFFIXES = ["-Lab", "-Lab", "-Lab", "", "-X"]

def gen_wave(n, count=187):
    bank = {x.lower() for x in load_bank()}
    rng = random.Random(10_000 + n)
    combos = [(m, t, s) for m in MODIFIERS for t in TOPICS for s in SUFFIXES]
    rng.shuffle(combos)
    out, seen = [], set()
    for m, t, s in combos:
        name = f"Quantum{m}{t}{s}" if m != "Quantum" else f"Quantum{t}{s}"
        key = name.lower()
        if key in bank or key in seen:
            continue
        seen.add(key); out.append(name)
        if len(out) == count:
            break
    return out

def split_plan(path, cap=CAP):
    path = Path(path)
    files = []
    for f in sorted(path.glob("*.py")):
        size = f.stat().st_size
        modules = 1
        if size > cap:
            data = f.read_bytes()
            mods, cur = 1, 0
            for line in data.split(b"\n"):
                cur += len(line) + 1
                if cur > cap * 0.92:
                    mods += 1; cur = 0
            modules = mods
        files.append({"file": f.name, "bytes": size, "modules_needed": modules})
    return files

def run_checks():
    items = []
    bank = load_bank()
    items.append(("name bank loads 9537 divisions", len(bank) == 9537))
    wave = gen_wave(52)
    items.append(("wave 52 generates exactly 187 names", len(wave) == 187))
    items.append(("wave 52 names unique", len(set(x.lower() for x in wave)) == 187))
    items.append(("wave 52 zero collisions vs bank",
                  not ({x.lower() for x in wave} & {x.lower() for x in bank})))
    items.append(("wave generation deterministic", gen_wave(52) == wave))
    plan = split_plan(WS / "q187x51")
    items.append(("split planner reads Q187x51", len(plan) >= 5))
    items.append(("split planner keeps every module under cap",
                  all(p["bytes"] / max(p["modules_needed"], 1) <= CAP for p in plan)))
    items.append(("cap is the connector cap 5.2MB", CAP == 5_200_000))
    return items

def main(argv):
    mode = argv[1] if len(argv) > 1 else "checks"
    if mode == "checks":
        items = run_checks()
        ok = sum(1 for _, v in items if v)
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"CHECKS {ok}/{len(items)}")
        return 0 if ok == len(items) else 1
    if mode == "wave":
        n = int(argv[2]) if len(argv) > 2 else 52
        names = gen_wave(n)
        print(f"wave {n}: {len(names)} collision-checked names")
        for i, x in enumerate(names, 1):
            print(f"{i:>3} {x}")
        return 0
    if mode == "split":
        target = WS / (argv[2].lower() if len(argv) > 2 else "q187x51")
        for p in split_plan(target):
            print(f"{p['file']:<22} {p['bytes']:>9} bytes  modules {p['modules_needed']}")
        return 0
    if mode == "plan":
        names = gen_wave(52)
        print(f"next wave: Q187x52 = Q187x51 + 187 new divisions = {9537 + 187} total")
        print(f"names ready: {len(names)} (first {names[0]}, last {names[-1]})")
        for p in split_plan(WS / "q187x51"):
            print(f"reference split {p['file']}: {p['modules_needed']} module(s)")
        return 0
    print(__doc__)
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
