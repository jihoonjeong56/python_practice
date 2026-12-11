import numpy as np

doc_matrix = np.array([
    [0.9, 0.0, 0.1],
    [0.0, 0.9, 0.1], 
    [0.1, 0.0, 0.9],
    [0.8, 0.1, 0.0]
])
query = np.array([0.85, 0.05, 0.05])

print(doc_matrix @ query)
#[0.77  0.05  0.13  0.685]

import pandas as pd

eval_logs = pd.DataFrame({
    "question": ["Q1","Q2","Q3","Q4","Q5","Q6"],
    "chunk_size": [200, 200, 200, 500,500,500],
    "is_correct": [True, True, False, True, False, False],
    "latency_sec": [1.1, 1.3, 1.2, 1.8, 2.0, 1.9],
})

summary = eval_logs.groupby("chunk_size").agg(
    accuracy = ("is_correct", "mean"),
    avg_latency = ("latency_sec", "mean")
)

print(summary)