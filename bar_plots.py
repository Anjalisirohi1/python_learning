###BAR PLOTS
import numpy as np
import matplotlib.pyplot as plt
#
# courses = ['GenAI','HLD','DSA','CPP']
# students = [2300,3400,2500,2800]
#
# plt.bar(courses,students,width=0.4,align='center',edgecolor='black',linewidth=2,color='yellow',hatch='*')
# plt.xlabel('Courses')
# plt.ylabel('No of students')
# plt.title('Number of students enrolled in courses')
# plt.show()

courses = ['GenAI','HLD','DSA','CPP']
students = [2300,3400,2500,2800]
hatches = ['/','*','o','\\''-']
bar_colors = ['red','pink','yellow','magenta']

bar = plt.bar(courses,students,width=0.4,align='center',linewidth=2,hatch='*')
for bar,hatch,color in zip(bar,hatches,bar_colors):
     bar.set_hatch(hatch)
     bar.set_color(color)
     bar.set_edgecolor('black')

plt.xlabel('Courses')
plt.ylabel('No of students')
plt.grid(True)
plt.title('Number of students enrolled in courses')


plt.show()