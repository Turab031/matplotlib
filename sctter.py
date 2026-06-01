#%%

import matplotlib.pyplot as plt

Name= [
        "Person A", "Person B", "Person C", "Person D", "Person E",
        "Person F", "Person G", "Person H", "Person I", "Person J"]

Age= [25, 30, 22, 35, 28, 40, 27, 32, 24, 38]
BP=[120, 125, 118, 130, 122, 135, 121, 128, 119, 132]

# %%
plt.scatter(Age,BP)

plt.title("age vs bp")

plt.xlabel("age")
plt.ylabel("blood pressure")
# %%
