# knapsack_bruteforce.py
def knapsack_bruteforce(items, capacity):
    best = 0

    def rec(i, weight, cost):
        nonlocal best
        if weight > capacity:
            return
        if i == len(items):
            if cost > best:
                best = cost
            return
        rec(i + 1, weight, cost)
        rec(i + 1, weight + items[i][0], cost + items[i][1])

    rec(0, 0, 0)
    return best
