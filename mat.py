import numpy as np
import matplotlib.pyplot as plt

# evenly sampled time at 200ms intervals
# t = np.arange(0., 5., 0.2)
# print(t)
# # red dashes, blue squares and green triangles
# plt.plot(t, t, 'r--', t, t**2, 'bs', t, t**3, 'g^')
# plt.show()

# t = np.arange(0,5,0.2)
# plt.figure()
# plt.plot(t,t,'r--')
# plt.show()
# plt.figure()
# plt.plot(t,t**2,'bs')
# plt.show()
# plt.figure()
# plt.plot(t,t**3,'g^')
# plt.show()


#MAKING SUBPLOTS
# t = np.arange(0,5,0.2)
# plt.figure()
# plt.subplot(1,3,1)
# plt.plot(t,t,'r--')
# plt.subplot(1,3,2)
# plt.plot(t,t**2,'bs')
# plt.subplot(1,3,3)
# plt.plot(t,t**3,'g^')
# plt.show()

# t = np.arange(0,5,0.2)
# plt.figure()
# plt.subplot(3,1,1)
# plt.plot(t,t,'r--')
# plt.subplot(3,1,2)
# plt.plot(t,t**2,'bs')
# plt.subplot(3,1,3)
# plt.plot(t,t**3,'g^')
# plt.show

# t = np.arange(0,5,0.2)
# plt.figure()
# plt.subplot(1,3,1)
# plt.plot(t,t,'r--')
# plt.xlabel('t values')
# plt.ylabel('output values')
# plt.title('Linear Subplot')
#
# plt.subplot(1,3,2)
# plt.plot(t,t**2,'bs')
# plt.xlabel('t values')
# plt.ylabel('output values')
# plt.title('Quadratic Subplot')
#
# plt.subplot(1,3,3)
# plt.plot(t,t**3,'g^')
# plt.xlabel('t values')
# plt.ylabel('output values')
# plt.title('Cubic Subplot')
#
# plt.suptitle('Different functions of t')
# plt.tight_layout()
#
# plt.show()


x = np.linspace(1,10,100)
fig,axes = plt.subplots(2,3)
axes[0,0].plot(x,np.sin(x))
axes[0,0].set_title('Sine function')
axes[0,0].set_xlabel('x')
axes[0,0].set_ylabel('y')

axes[0,1].plot(x,np.cos(x))
axes[0,1].set_title('Cosine function')
axes[0,1].set_xlabel('x')
axes[0,1].set_ylabel('y')

axes[0,2].plot(x,np.cos(x))
axes[0,2].set_title('Tan function')
axes[0,2].set_xlabel('x')
axes[0,2].set_ylabel('y')

axes[1,0].plot(x,np.exp(x))
axes[1,0].set_title('Exponential function')
axes[1,0].set_xlabel('x')
axes[1,0].set_ylabel('y')

axes[1,1].plot(x,np.sqrt(x))
axes[1,1].set_title('Square root function')
axes[1,1].set_xlabel('x')
axes[1,1].set_ylabel('y')

axes[1,2].plot(x,np.log(x))
axes[1,2].set_title('Logarithmic function')
axes[1,2].set_xlabel('x')
axes[1,2].set_ylabel('y')

plt.tight_layout()
plt.show()
