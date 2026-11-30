# greedy_knapsack.py
def greedy_knapsack(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[1], reverse=True)
    total_weight = 0
    total_cost = 0
    for weight, cost in sorted_items:
        if total_weight + weight <= capacity:
            total_weight += weight
            total_cost += cost
    return total_cost
