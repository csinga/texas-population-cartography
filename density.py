"""Population map design in Texas."""

from bisect import bisect_right
from collections import defaultdict
from math import isfinite


def analyze(data):
    cuts = data["breaks"]
    if cuts!=sorted(set(cuts)) or any(v<0 or not isfinite(v) for v in cuts):
        raise ValueError("Invalid class breaks")
    labels = defaultdict(list)
    rows = {}
    population = land = 0
    for key,label,n,area in data["zones"]:
        if key in rows or not label.strip() or not isfinite(area) or area<=0:
            raise ValueError("Check IDs, labels and areas")
        labels[label.strip().casefold()].append(key)
        if n is None:
            rows[key] = None
            continue
        if not isfinite(n) or n<0:
            raise ValueError("Invalid population")
        population += n
        land += area
        rows[key] = dict(per_km2=round(n/area,3), band=bisect_right(cuts,n/area))
    return dict(zones=rows, regional_per_km2=round(population/land,3) if land else None,
                duplicate_labels={k:v for k,v in labels.items() if len(v)>1})

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
