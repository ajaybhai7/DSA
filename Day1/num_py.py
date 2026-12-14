import numpy as np

# Maan lo features hain: [Coding, Math, Gaming]
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

user_a = np.array([0.9, 0.8, 0.1])
user_b = np.array([0.85, 0.75, 0.2])  # A jaisa interest
ans = cosine_similarity(user_a, user_b)
# user_c = np.array([0.1, 0.2, 0.95])
# print(user_a*2)
# ans1 = np.dot(user_a, user_b)
# ans2 = np.dot(user_a, user_c)
print(ans)
# print(ans2)