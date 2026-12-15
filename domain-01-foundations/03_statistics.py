import math

rewards = [0, 100, 0, 100, 50]

mean = sum(rewards) / len(rewards)

variance = sum(
    (reward - mean) ** 2
    for reward in rewards
) / len(rewards)

standard_deviation = math.sqrt(variance)

print("Mean:", mean)
print("Variance:", variance)
print("Standard deviation:", standard_deviation)