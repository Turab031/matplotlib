#%%
import matplotlib.pyplot as plt
import numpy as np
# %%
oscar =[
    "dark knight",
    "hurt locker",
    "king's speech",
    "artist",
    "argo"
]

years = [2008,2009,2010,2011,2012]

oscar_revenue=[1005,170,427,133,132]

plt.bar(oscar,oscar_revenue,color="purple")
plt.title("movie revenue")
plt.xlabel("movies")
plt.ylabel("revenue($M)")
plt.tight_layout()
for  i in range(len(years)):
    plt.text(oscar[i],oscar_revenue[i]+20,str(oscar_revenue[i]),ha="center")


plt.ylim(0,max(oscar_revenue)+70)
# %%


oscar =[
    "dark knight",
    "hurt locker",
    "king's speech",
    "artist",
    "argo"
]

years = [2008,2009,2010,2011,2012]

oscar_revenue=[1005,170,427,133,132]

x = np.arange(len(years))
non_oscar =["slumdog","avatar","inception","hugo","lincoln"]
non_oscar_revenue=[378,2788,829,185,275]
width = 0.4
plt.title("oscar vs non_oscar movies")
plt.xlabel("years")
plt.ylabel("revenue in($M)")
plt.bar(x-width/2,oscar_revenue,width,label="oscar movies")
plt.bar(x+width/2,non_oscar_revenue,width,label = "non oscaar movies")
plt.legend()



# %%
