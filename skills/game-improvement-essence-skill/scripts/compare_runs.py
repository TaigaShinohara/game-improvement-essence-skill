"""Compare a balanced table of runs. Scores must be comparable and higher is better."""
import argparse
import csv
import json
import math
import statistics

FIELDS = ["version", "case", "policy", "score", "success"]


def summarize(stream, baseline):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("expected header: " + ",".join(FIELDS))
    runs = {}
    for line, row in enumerate(reader, 2):
        if len(row) != len(FIELDS) or any(not item.strip() for item in row):
            raise ValueError(f"missing or extra data on row {line}")
        version, case, policy, raw_score, success = map(str.strip, row)
        score = float(raw_score)
        if not math.isfinite(score) or success not in ("0", "1"):
            raise ValueError(f"invalid score or success on row {line}")
        group = runs.setdefault(version, {})
        if (case, policy) in group:
            raise ValueError(f"duplicate case and policy on row {line}")
        group[case, policy] = (score, int(success))
    if baseline not in runs:
        raise ValueError("baseline not found")
    if len(runs) < 2:
        raise ValueError("at least two versions required")
    base = runs[baseline]
    cases = sorted({case for case, _ in base})
    policies = sorted({policy for _, policy in base})
    if len(base) != len(cases) * len(policies):
        raise ValueError("incomplete baseline grid")
    report = {}
    for name, records in runs.items():
        if records.keys() != base.keys():
            raise ValueError("unmatched cases or policies for " + name)
        best = {c: max(records[c, p][0] for p in policies) for c in cases}
        report[name] = {}
        for p in policies:
            scores = [records[c, p][0] for c in cases]
            changes = [records[c, p][0] - base[c, p][0] for c in cases]
            report[name][p] = {
                "cases": len(cases),
                "mean": statistics.fmean(scores),
                "population_variance": statistics.pvariance(scores),
                "successes": sum(records[c, p][1] for c in cases),
                "best_including_ties": sum(records[c, p][0] == best[c] for c in cases),
                "mean_delta": statistics.fmean(changes),
                "delta_population_variance": statistics.pvariance(changes),
                "lower_score_cases": [c for c, d in zip(cases, changes) if d < 0],
                "lost_success_cases": [c for c in cases if base[c, p][1] > records[c, p][1]],
            }
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--baseline", required=True)
    args = parser.parse_args()
    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as source:
            report = summarize(source, args.baseline)
        print(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2))
    except (ValueError, OSError, csv.Error, OverflowError) as exc:
        parser.error(str(exc))
