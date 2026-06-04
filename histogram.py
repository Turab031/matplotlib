#%%
import matplotlib.pyplot as plt
import numpy as np 

# %%
np.random.seed(0)
scores = np.random.normal(70,10,100)
plt.hist(scores,edgecolor="black",bins=5)
# %%

fraud_transaction = [
    45000,
    72000,
    98000,
    65000,
    78000,
    54000,
    92000,
    61000,
    85000,
    47000,
    73000,
    56000,
    89000,
    68000,
    99000,
    52000,
    76000
]


legit_transaction = [
    1200,
    850,
    300,
    1500,
    2200,
    500,
    1800,
    950,
    1400,
    2500,
    1750,
    900,
    3200,
    1100,
    2700,
    1600,
    800
]

# %%

plt.hist(fraud_transaction,color="red",edgecolor="black",label="fraud",bins=10,alpha=0.5)

plt.hist(legit_transaction,color="green",bins=10,label="legit",edgecolor="black",alpha=0.5)

# %%

marks = [
    45, 67, 89, 72, 56,
    91, 78, 63, 84, 59,
    73, 88, 95, 61, 70,
    82, 54, 77, 68, 93
]

plt.hist(marks,color="skyblue",bins=4,edgecolor="black")
plt.axvline(
    x=50,
    label="student who got above 50",
    linewidth="2",
    color="red",
    linestyle="--"
)
plt.ylabel("number of students")
plt.xlabel("marks")
plt.title("distribution of marks for students")
# %%


