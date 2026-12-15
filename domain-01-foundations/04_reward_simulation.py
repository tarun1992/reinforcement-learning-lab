import random

random.seed(42)

strategies = {
    "rule_based": {
        "accuracy": 0.75,
        "time": 2,
        "cost": 1
    },
    "graph_based": {
        "accuracy": 0.92,
        "time": 5,
        "cost": 2
    },
    "enhanced": {
        "accuracy": 0.98,
        "time": 12,
        "cost": 5
    }
}


def simulate_reward(strategy):
    correct = int(
        random.random() < strategy["accuracy"]
    )

    reward = (
        100 * correct
        - 2 * strategy["time"]
        - 3 * strategy["cost"]
    )

    return reward


for name, strategy in strategies.items():

    rewards = [
        simulate_reward(strategy)
        for _ in range(10000)
    ]

    average = sum(rewards) / len(rewards)

    print(
        f"{name}: "
        f"Average reward = {average:.2f}"
    )