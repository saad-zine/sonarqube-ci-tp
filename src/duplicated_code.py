def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["above_average"] = sum(1 for value in sales if value > result["average"])
    result["below_average"] = sum(1 for value in sales if value < result["average"])
    result["positive"] = sum(1 for value in sales if value > 0)
    result["negative"] = sum(1 for value in sales if value < 0)
    result["zero"] = sum(1 for value in sales if value == 0)
    result["first"] = sales[0] if sales else 0
    result["last"] = sales[-1] if sales else 0
    result["doubled_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["summary"] = f"{result['count']} valeurs, total {result['total']}"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["above_average"] = sum(1 for value in purchases if value > result["average"])
    result["below_average"] = sum(1 for value in purchases if value < result["average"])
    result["positive"] = sum(1 for value in purchases if value > 0)
    result["negative"] = sum(1 for value in purchases if value < 0)
    result["zero"] = sum(1 for value in purchases if value == 0)
    result["first"] = purchases[0] if purchases else 0
    result["last"] = purchases[-1] if purchases else 0
    result["doubled_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["summary"] = f"{result['count']} valeurs, total {result['total']}"
    return result
