items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy(items, budget):
    order = sorted(items.items(),
                   key=lambda x: x[1]["calories"] / x[1]["cost"],
                   reverse=True)
    chosen = []
    total_cost = 0
    total_cal = 0
    for name, data in order:
        if total_cost + data["cost"] <= budget:
            chosen.append(name)
            total_cost += data["cost"]
            total_cal += data["calories"]
    return chosen, total_cost, total_cal


def dp(items, budget):
    names = list(items.keys())
    n = len(names)
    dp = [0] * (budget + 1)
    choice = [[False] * (budget + 1) for _ in range(n)]
    for i in range(n):
        cost = items[names[i]]["cost"]
        cal = items[names[i]]["calories"]
        for b in range(budget, cost - 1, -1):
            if dp[b - cost] + cal > dp[b]:
                dp[b] = dp[b - cost] + cal
                choice[i][b] = True
    chosen = []
    b = budget
    for i in range(n - 1, -1, -1):
        if choice[i][b]:
            chosen.append(names[i])
            b -= items[names[i]]["cost"]
    total_cost = budget - b
    total_cal = dp[budget]
    chosen.reverse()
    return chosen, total_cost, total_cal

budget = 80
print("Greedy:", greedy(items, budget))
print("DP:", dp(items, budget))