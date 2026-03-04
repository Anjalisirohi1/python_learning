import numpy as np
import matplotlib.pyplot as plt

ages = [34,23,78,54,67,45,21,54,98,76]
sorted_ages = np.sort(ages)
print(sorted_ages)
plt.hist(ages,bins = 5,orientation='horizontal',linewidth = 2,edgecolor ='black',color='magenta')
plt.xlabel('Count')
plt.ylabel('Ages')
plt.title('Ages plot')
plt.show()