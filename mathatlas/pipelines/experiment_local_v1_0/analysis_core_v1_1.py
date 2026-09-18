"""Task-keyed descriptive analysis; no model calls or gold-answer access."""
import numpy as np


def unique_rows(rows, key):
    result = {}
    for row in rows:
        value = key(row)
        if value in result:
            raise ValueError("duplicate record identity")
        result[value] = row
    return result


def normalize_model(model):
    return model if model.startswith(("api:", "local:")) else "local:" + model


def join_scores(tasks, answers, scores):
    """Reject missing/extra evidence instead of silently scoring it as a failure."""
    task_map = unique_rows(tasks, lambda r: r["task_id"])
    answer_map = unique_rows(answers, lambda r: r["run_id"])
    score_map = unique_rows(scores, lambda r: r["run_id"])
    if set(answer_map) != set(score_map):
        raise ValueError("answer/score coverage mismatch")
    groups = {}
    for rid, answer in answer_map.items():
        task_id = answer["task_id"]
        if task_id not in task_map or answer["tier"] != task_map[task_id]["tier"]:
            raise ValueError("task identity/tier mismatch")
        verified = score_map[rid]["verified"]
        if type(verified) is not bool:
            raise ValueError("verified must be boolean")
        if answer.get("gen_failed", False) and verified:
            raise ValueError("generation failure cannot be verified")
        key = (normalize_model(answer["model"]), answer["arm"])
        group = groups.setdefault(key, {})
        if task_id in group:
            raise ValueError("duplicate model/arm/task")
        group[task_id] = int(verified)
    for group in groups.values():
        if set(group) != set(task_map):
            raise ValueError("incomplete model/arm task coverage")
    for model in {key[0] for key in groups}:
        expected = {"K0", "K2D"} if model.startswith("api:") else {"K0", "K1", "K2", "K2D"}
        if {arm for m, arm in groups if m == model} != expected:
            raise ValueError("model arm coverage mismatch")
    return task_map, groups


def paired_cluster_interval(left, right, families, seed=20260903, draws=10000):
    """Resample families and use sum(task differences)/sum(task counts).

    This estimates the same task-weighted difference as the point estimate,
    including when the clusters have unequal sizes. Ordering is immaterial.
    """
    if set(left) != set(right) or set(left) != set(families) or not left:
        raise ValueError("paired task sets differ or are empty")
    task_ids = sorted(left)
    family_ids = sorted(set(families.values()))
    positions = {fid: i for i, fid in enumerate(family_ids)}
    sums = np.zeros(len(family_ids))
    sizes = np.zeros(len(family_ids), dtype=np.int64)
    for tid in task_ids:
        i = positions[families[tid]]
        sums[i] += left[tid] - right[tid]
        sizes[i] += 1
    rng = np.random.default_rng(seed)
    chosen = rng.integers(0, len(family_ids), size=(draws, len(family_ids)))
    samples = sums[chosen].sum(axis=1) / sizes[chosen].sum(axis=1)
    lo, hi = np.quantile(samples, [0.05, 0.95])
    return {"mean": float(sums.sum() / sizes.sum()), "lb95": float(lo),
            "ub95": float(hi), "n_tasks": len(task_ids), "n_families": len(family_ids)}


def describe_interval(interval, margin=0.05):
    if interval["lb95"] > 0:
        return "EXPLORATORY_POSITIVE_INTERVAL"
    if interval["ub95"] < 0:
        return "EXPLORATORY_NEGATIVE_INTERVAL"
    if interval["lb95"] > -margin:
        return "EXPLORATORY_WITHIN_MARGIN"
    return "INCONCLUSIVE"
