from collections import defaultdict


def build_performance_report(rows):
    data = defaultdict(list)

    for row in rows:
        data[row["position"]].append(float(row["performance"]))

    result = []
    for position, values in data.items():
        avg = sum(values) / len(values)
        result.append((position, round(avg, 2)))

    result.sort(key=lambda x: x[1], reverse=True)
    return result
