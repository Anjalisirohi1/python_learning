import numpy as np
import matplotlib.pyplot as plt
###3D scattered plot
# ax = plt.axes(projection = '3d')
#
# x = np.random.rand(100)*10
# y = np.random.rand(100)*10
# z = np.random.rand(100)*10
# ax.scatter(x,y,z)
# ax.set_xlabel('x')
# ax.set_ylabel('y')
# ax.set_zlabel('z')
# ax.set_title("3D Scatterd plot")


####3D curve plots
# ax = plt.axes(projection = '3d')
# x = np.arange(0,50,0.1)
# y = np.sin(x)
# z = np.cos(x)
#
# ax.plot(x,y,z)
# plt.show()

####3D bar plots
# ax = plt.axes(projection = '3d')
# x =np.random.randint(1,10,5)
# y =np.random.randint(1,10,5)
# z =np.zeros(5)
# dx =np.ones(5)
# dy =np.ones(5)
# dz =np.random.randint(1,10,5)
# print(x,y,z,dx,dy,dz)
#
# ax.bar3d(x,y,z,dx,dy,dz)
# ax.set_xlabel('x')
# ax.set_ylabel('y')
# ax.set_zlabel('z')
# plt.show()

####3D plot surface
ax = plt.axes(projection = '3d')

X = np.arange(-5, 5, 0.25)
Y = np.arange(-5, 5, 0.25)
X, Y = np.meshgrid(X, Y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

ax.plot_surface(X,Y,Z,cmap = 'plasma')
plt.show()
