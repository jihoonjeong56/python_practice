import numpy as np

def softmax_with_temp(scores, temperature):
    scores = np.array(scores) / temperature
    exp = np.exp(scores - scores.max())
    return exp / exp.sum()

scores = [3.0, 2.0, 1.0]
print(softmax_with_temp(scores, 0.5))
print(softmax_with_temp(scores, 2.0))