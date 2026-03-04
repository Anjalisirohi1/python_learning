from cProfile import label

import matplotlib.pyplot as plt
from matplotlib.lines import lineStyles

# plt.plot([1,2,3,4])
# plt.show()
#
# plt.plot([1,2,3,4],[4,5,6,7])
# plt.show()

x = [1,2,3,4]
dsa_marks = [65,70,83,95]
ml_marks = [70,82,90,100]
plt.plot(x,dsa_marks,label = "dsa_marks",color='m',linewidth='2',marker='*',linestyle='--',markersize = '10')
plt.plot(x,ml_marks,label = "ml_marks")
plt.title("Marks corresponding to no of hours study",
          fontdict={'fontname': 'comic sans ms','fontweight': 10,'color':'blue'})
plt.xlabel("No of hrs of study")
plt.ylabel("Marks")
plt.xticks([1,2,3,4])
plt.yticks([60,70,80,90,100])

plt.legend(loc="lower right")
plt.show()
