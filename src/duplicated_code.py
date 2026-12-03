def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["above_average"] = sum(1 for value in values if value > result["average"])
    result["below_average"] = sum(1 for value in values if value < result["average"])
    result["positive"] = sum(1 for value in values if value > 0)
    result["negative"] = sum(1 for value in values if value < 0)
    result["zero"] = sum(1 for value in values if value == 0)
    result["first"] = values[0] if values else 0
    result["last"] = values[-1] if values else 0
    result["doubled_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["summary"] = f"{result['count']} valeurs, total {result['total']}"
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["above_average"] = sum(1 for value in values if value > result["average"])
    result["below_average"] = sum(1 for value in values if value < result["average"])
    result["positive"] = sum(1 for value in values if value > 0)
    result["negative"] = sum(1 for value in values if value < 0)
    result["zero"] = sum(1 for value in values if value == 0)
    result["first"] = values[0] if values else 0
    result["last"] = values[-1] if values else 0
    result["doubled_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["summary"] = f"{result['count']} valeurs, total {result['total']}"
    return result
