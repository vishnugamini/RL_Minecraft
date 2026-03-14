from collections import Counter, defaultdict


def exact_match(pred, gold):
    return int(pred == gold)


def step_f1(pred, gold):
    pred_counts = Counter(pred)
    gold_counts = Counter(gold)

    overlap = sum(min(pred_counts[s], gold_counts[s]) for s in pred_counts)
    pred_total = sum(pred_counts.values())
    gold_total = sum(gold_counts.values())

    if pred_total == 0 or gold_total == 0:
        return 0.0

    precision = overlap / pred_total
    recall = overlap / gold_total

    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def edit_distance(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost,
            )
    return dp[n][m]


def normalized_edit_distance(pred, gold):
    denom = max(len(pred), len(gold), 1)
    return edit_distance(pred, gold) / denom


TASK_REQUIREMENTS = {
    "obtain_iron_pickaxe": [
        "get_wood",
        "craft_wooden_pickaxe",
        "mine_stone",
        "craft_stone_pickaxe",
        "mine_iron",
        "smelt_iron",
        "craft_iron_pickaxe",
    ],
    "obtain_stone_pickaxe": [
        "get_wood",
        "craft_wooden_pickaxe",
        "mine_stone",
        "craft_stone_pickaxe",
    ],
    "obtain_bed": [
        "get_wood",
        "get_wool",
        "craft_bed",
    ],
}


def task_validity(task, pred):
    required = TASK_REQUIREMENTS.get(task, [])
    if not required:
        return 0.0
    present = sum(1 for step in required if step in pred)
    return present / len(required)


class ReasoningPathEvaluator:
    def evaluate_sample(self, sample, prediction):
        gold = sample["reasoning_path"]
        task = sample["task"]

        return {
            "exact_match": exact_match(prediction, gold),
            "step_f1": step_f1(prediction, gold),
            "normalized_edit_distance": normalized_edit_distance(prediction, gold),
            "task_validity": task_validity(task, prediction),
        }

    def evaluate_dataset(self, model, dataset):
        all_results = []
        by_biome = defaultdict(list)
        by_structure = defaultdict(list)
        by_task = defaultdict(list)

        for sample in dataset:
            prediction = model.eval(sample)
            metrics = self.evaluate_sample(sample, prediction)
            all_results.append(metrics)

            by_biome[sample["biome"]].append(metrics)
            by_structure[sample["nearby_structure"]].append(metrics)
            by_task[sample["task"]].append(metrics)

        def average(results):
            if not results:
                return {}
            keys = results[0].keys()
            return {k: sum(r[k] for r in results) / len(results) for k in keys}

        return {
            "overall": average(all_results),
            "by_biome": {k: average(v) for k, v in by_biome.items()},
            "by_structure": {k: average(v) for k, v in by_structure.items()},
            "by_task": {k: average(v) for k, v in by_task.items()},
        }
