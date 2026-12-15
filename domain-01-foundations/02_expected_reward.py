import random

random.seed(42)

acceptance_probability = 0.3
total_customers = 1000

accepted = 0

for _ in range(total_customers):
    if random.random() < acceptance_probability:
        accepted += 1

rejected = total_customers - accepted

print("Accepted:", accepted)
print("Rejected:", rejected)
print("Observed probability:", accepted / total_customers)