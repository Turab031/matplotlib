#%%
import matplotlib.pyplot as plt
import numpy as np
# %%
data =[7,8,5,6,9,4,10,12,15]

plt.boxplot(data)
plt.grid(True)
# %%

grp1 = np.random.normal(50,10,100)
grp2 = np.random.normal(60,15,100)

plt.boxplot([grp1,grp2],label=["group1","group2"])



# %%
days=["mon","tue","wed","thurs","fri","sat","sun"]
direct =[50,60,70,80,90,100,110]
organic=[30,40,50,55,60,70,80]
social=[20,25,30,35,40,50,60]
plt.stackplot(days,direct,organic,social,labels=["direct","organic","social"])
plt.title("marketing data for week")
plt.xlabel("days")
plt.ylabel("no of customers")
plt.legend()
plt.grid(True)
# %%
