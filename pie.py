#%%
import matplotlib.pyplot as plt
# %%
expenses = ["salaries","rent","marketing","r&d" ,"misc"]
amount = [500,150,120,100,50]

explode =[0,0.4,0,0.2,0]

plt.pie(amount,labels=expenses,autopct="%1.1f%%",
        wedgeprops={
            "edgecolor":"black",
            "linewidth":1,
            "linestyle":"--",
          
        },
        explode=explode,
        shadow=True
        

        )
# %%
