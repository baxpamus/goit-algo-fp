import random

N = 100000
counts = {i: 0 for i in range(2, 13)}

for _ in range(N):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    s = d1 + d2
    counts[s] += 1

theory = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36, 7: 6/36,
    8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
}

print('Сума Monte-Carlo   Теорія')
print("-" * 30)

for s in range(2, 13):
    mc_prob = counts[s] / N
    print(f"{s:<5}{mc_prob:<15.4f}{theory[s]:.4f}")