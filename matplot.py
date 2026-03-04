import matplotlib.pyplot as plt

x = [1,2,3,4]
dsa_marks = [65,70,83,95]
ml_marks = [70,82,90,100]
#shorthand notation-positional it's not going to work everywhere
plt.plot(x,dsa_marks,'r*--',label = "dsa_marks")#r for red color * for marker -- for lineStyles
plt.plot(x,ml_marks,label = "ml_marks")
plt.title("Marks corresponding to no of hours study")
plt.xlabel("No of hrs of studied",fontdict={'fontname': 'times new roman','fontweight': 20,'fontsize':20,'color':'red'})
plt.ylabel("Marks",fontdict={'fontname': 'times new roman','fontweight': 8,'color':'red'})
plt.xticks([1,2,3,4])
plt.yticks([60,70,80,90,100])

plt.legend(loc="lower right")
plt.savefig("marks.png",dpi =1000,transparent = 1 )
plt.show()
