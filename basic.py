#%%
import matplotlib.pyplot as plt
# %%

x  = [1,2,3,4]
y = [5,6,7,8]

plt.plot(x,y)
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

plt.plot(years,oscar_revenue)
plt.title("oscar revenue")
plt.xlabel("years")
plt.ylabel("revenue(in $M)")
# %%
non_oscar =["slumdog","avatar","inception","hugo","lincoln"]
non_oscar_revenue=[378,2788,829,185,275]

plt.plot(years,oscar_revenue ,label="oscar movies")

plt.title("oscar movie vs non-oscar movie revenue")

plt.plot(years,non_oscar_revenue,label="non-oscar movies")
plt.xlabel("year")
plt.ylabel("revenue (in $M)")
plt.legend()

# %%
