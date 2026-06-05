#%%
import matplotlib.pyplot as plt
import numpy as np

# %%
x =[1,2,3,4,5,6,7,8,9,10]

y1 = [np.sqrt(i) for i in x]

y2 =[i*2 for i in x]

y3 = [i**2 for i in x]

y4 =[ i**3 for i in x]

plt.subplot(2,2,1)
plt.plot(x,y1)
plt.title("plot1-sqr-root")

plt.subplot(2,2,2)
plt.plot(x,y2)
plt.title("plot2-double of numbers")


plt.subplot(2,2,3)
plt.plot(x,y3)
plt.title("plot-3 squares of number")


plt.subplot(2,2,4)

plt.plot(x,y4)

plt.title("plot-4  cube of numbers")
plt.tight_layout()

#%%
fig,ax = plt.subplots(2,2)

ax[0][0].plot(x,y1)
ax[0][0].set_title("plot1-square root")



ax[0][1].plot(x,y2)
ax[0][1].set_title("plot2-doubles")

ax[1][0].plot(x,y3)
ax[1][0].set_title("plot3-squares")
ax[1][1].plot(x,y4)
ax[1][1].set_title("plot4-cubes")
plt.tight_layout()



# %%

