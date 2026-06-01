#%%

import matplotlib.pyplot as plt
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

non_oscar =["slumdog","avatar","inception","hugo","lincoln"]
non_oscar_revenue=[378,2788,829,185,275]

plt.plot(years,oscar_revenue ,"o--r",label="oscar movies")

plt.title("oscar movie vs non-oscar movie revenue")

plt.plot(years,non_oscar_revenue,"<-y",label="non-oscar movies")
plt.xlabel("year")
plt.ylabel("revenue (in $M)")
plt.legend()


# %%
plt.plot(years,oscar_revenue ,label="oscar movies")

plt.title("oscar movie vs non-oscar movie revenue")

plt.plot(years,non_oscar_revenue,label="non-oscar movies")
plt.xlabel("year")
plt.ylabel("revenue (in $M)")
plt.legend()
plt.grid()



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

plt.plot(oscar,oscar_revenue)
plt.title("movie revenue")
plt.xlabel("movies")
plt.ylabel("revenue($M)")
plt.tight_layout()
# %%

plt.savefig("final_plot.png")

# %%


