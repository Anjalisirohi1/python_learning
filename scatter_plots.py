from cProfile import label

import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(100)*10
y = np.random.rand(100)*10

plt.scatter(x,y,marker='D',edgecolors='black',linewidths=2,alpha=0.6,s=30,label='Random')
plt.legend(loc='lower right')
plt.grid(True)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('random scattered plot')
plt.xticks([0,5,10])
plt.yticks([0,5,10])
plt.show()