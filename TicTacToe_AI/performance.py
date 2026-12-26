
import time
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import minimax as ai


# Create results folder
os.makedirs("results", exist_ok=True)


# Test boards
test_boards = [

    ["X", "O", "X",
     " ", "O", " ",
     " ", " ", "X"],

    ["X", "O", " ",
     " ", "X", " ",
     "O", "X", " "],

    ["X", "O", "X",
     "O", " ", " ",
     " ", "X", " "]
]


results = []

repetitions = 5


for board_number, board in enumerate(test_boards, start=1):

    print("\nTesting Board", board_number)

    # Minimax testing
    minimax_times = []
    minimax_states = 0

    for i in range(repetitions):

        ai.minimax_count = 0

        test_board = np.array(board, dtype=str).tolist()

        start = time.perf_counter()

        ai.minimax(test_board, True)

        end = time.perf_counter()

        minimax_times.append((end - start) * 1000)

        minimax_states = ai.minimax_count

    results.append({
        "Board": board_number,
        "Algorithm": "Minimax",
        "Explored States": minimax_states,
        "Time (ms)": sum(minimax_times) / repetitions
    })

    # Alpha-Beta testing
    alpha_beta_times = []
    alpha_beta_states = 0

    for i in range(repetitions):

        ai.alpha_beta_count = 0

        test_board = np.array(board, dtype=str).tolist()

        start = time.perf_counter()

        ai.alpha_beta(
            test_board,
            True,
            -float("inf"),
            float("inf")
        )

        end = time.perf_counter()

        alpha_beta_times.append((end - start) * 1000)

        alpha_beta_states = ai.alpha_beta_count

    results.append({
        "Board": board_number,
        "Algorithm": "Alpha-Beta",
        "Explored States": alpha_beta_states,
        "Time (ms)": sum(alpha_beta_times) / repetitions
    })


# Display results
df = pd.DataFrame(results)

print("\n===== PERFORMANCE RESULTS =====")

print(df.to_string(index=False))


# Calculate averages
average_results = df.groupby("Algorithm")[
    ["Explored States", "Time (ms)"]
].mean()

print("\n===== AVERAGE PERFORMANCE =====")

print(average_results)


# Save CSV file
df.to_csv("results/performance_results.csv", index=False)


# Graph 1: Explored States
plt.figure(figsize=(8, 5))

for algorithm in df["Algorithm"].unique():

    data = df[df["Algorithm"] == algorithm]

    plt.plot(
        data["Board"],
        data["Explored States"],
        marker="o",
        label=algorithm
    )

plt.title("Minimax vs Alpha-Beta: Explored States")
plt.xlabel("Test Board")
plt.ylabel("Explored States")
plt.legend()
plt.grid(True)

plt.savefig("results/explored_states.png")

plt.show()


# Graph 2: Execution Time
plt.figure(figsize=(8, 5))

for algorithm in df["Algorithm"].unique():

    data = df[df["Algorithm"] == algorithm]

    plt.plot(
        data["Board"],
        data["Time (ms)"],
        marker="o",
        label=algorithm
    )

plt.title("Minimax vs Alpha-Beta: Execution Time")
plt.xlabel("Test Board")
plt.ylabel("Time (ms)")
plt.legend()
plt.grid(True)

plt.savefig("results/execution_time.png")

plt.show()


print("\nResults saved in the results folder.")
