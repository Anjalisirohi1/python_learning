import numpy as np
import matplotlib.pyplot as plt

courses = ['GenAI','HLD','DSA','CPP']
students = [2300,3400,2500,2800]
explode= [0,0.2,0,0]
pie_colors = ['red','orange','yellow','magenta']

plt.pie(students,labels= courses,shadow=True,explode=explode,colors=pie_colors,autopct='%.2f%%')
plt.legend(loc = 'upper right')
plt.show()