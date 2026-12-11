"""Conservative self-assessment using the exact improvement formula in RUBRIC.md."""

import math


def improvement_rate(before, target, after):
    if any(value is None or not math.isfinite(value) for value in (before, target, after)):
        return 0.0
    if target == before:
        return 0.0
    return max(0.0, min(1.0, (after - before) / (target - before)))


def group_score(members):
    if not members:
        raise ValueError("Cần toàn bộ thành viên, kể cả người thiếu baseline")
    rates = [improvement_rate(m["before"], m["target"], m["after"]) for m in members]
    return {"rates": rates, "members": len(members), "mean_rate": sum(rates) / len(rates),
            "score_out_of_7": round(7 * sum(rates) / len(rates), 4)}
