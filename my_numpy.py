import numpy as np
import time

# a = [1,'a',"apple",2.1]
# print(type(a))
# arr = np.array(a)
# print(arr)
#
#CREATE ARRAYS USING IN BUILT FUNCTION
#
# a = np.array([[[1,2,3]]])
# print(a.ndim)
# print(a.shape)
# l= []
# for i in range(10):
#     l.append(i)
# print(l)
# ar = np.arange(0,11,2)
# print(ar)
#
# arr = np.linspace(0,1,10)
# print(arr)
#
# arr = np.logspace(1,3,3)
# print(arr)
#
# ar = np.zeros(5)
# print(ar)
#
# arr = np.zeros([2,3])
# print(arr)
#
# arr = np.ones([4,2],int)
# print(arr)
#
# arr = np.full(10,2)
# print(arr)
#
# arr = np.full([2,3],7)
# print(arr)
#
# arr = np.empty([2,3])
# print(arr)
#
# arr = np.random.rand(6)
# print(arr)
#
# arr = np.random.rand(2,3)
# print(arr)
#
# arr = np.random.randn(2,3)
# print(arr)
#
# arr = np.random.randint(10,100,(2,3))
# print(arr)
#
# #NUMPY DATA TYPES AND TYPE CASTING
#
# arr = np.array([1,2,3.1,4])
# print(arr)
# print(type(arr))
#
#
# lst = ["string",2,3,4.4]
# arr = np.array(lst)
#
# print(lst)
# print(arr)
# print(type(arr))
#
#
# arr = np.array(["1",23.4,68,98])
# print(arr.dtype)
#
#
# arr = np.array([1.45,2.2,3,34],dtype = np.int64)
# print(arr)
# print(arr.dtype)
#
#
# arr = np.array([1,2,3])
# print(arr)
# print(arr.dtype)
#
# new_arr = arr.astype(np.float64)
# print(new_arr)
# print(new_arr.dtype)
#
# new_arr2 = arr.astype(np.int64)
# print(new_arr2)
# print(new_arr2.dtype)
#
# string cannot be converted to integer or float
#
# # arr = np.array(['hello','er','23'])
# # print(arr)
# # print(arr.dtype)
# #
# # new_Arr = arr.astype(np.int64)
# # print(new_Arr)
#
# TO CREATE ARRAYS MANUALLY WITHOUT INBUILT FUNCTIONS
#
# arr = np.array([[1,2,3],
#                [4,5,6]])
# print(arr)
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.itemsize)
#
# arr = np.array([1,2,3,4,5,6])
# reshape_arr = arr.reshape(3,2)
# print(reshape_arr)
#
# reshape_arr2 = reshape_arr.reshape(2,3)
# print(reshape_arr2)
#
# ravel = reshape_arr2.ravel()
# ravel[0] = 34
# print(ravel)
# print(reshape_arr2)
#
# flat = reshape_arr2.flatten()
# flat[0] = 80
# print(flat)
# print(reshape_arr2)

#Arithmethic operations on arrays

#ADDITION

a = np.array([1,2,3])
b = np.array([4,5,6])
print(a+b)

#SUBTRACTION

a = np.array([1,4,6])
b = np.array([2,3,1])
print(a-b)

#DIVISION

print(a/b)#normal division
print(a//b)#interger division

#MULTIPLICATION

print(a*b)

#MODULUS -remainder

print(a%b)

#EXPONENT- power

print(a**b)

#UNIVERSAL ARRAYS - ufuncs
#square root
arr = np.array([1,4,9,16])
print(np.sqrt(arr))

#exponential
print(np.exp([1,2]))

#sine function

angles = np.array([0,np.pi,np.pi/2])
print(np.sin(angles))

#INDEXING AND SLICING

a= [1,2,3,4,5]
print(a[-1:-4])#it will give empty list because the default value is +1 and it will move in forward direction and after 5 list is empty
               #there are no elements
print(a[-1:-4:-1])
print(a[: :2])#output [1,3,5]

arr = np.array([10,20,30,40,50])
print(arr[::2])
print(arr[-1])

#multidimensional slicing

matrix = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
print(matrix[1: ,1: ])# output [[5 6]
                      #          [8 9]]

#INDEX ARRAYS - ADVANCED INDEXING
arr = np.array([10,20,30,40,50])
ind = [0,2,4]
print(np.take(arr,ind))

#iterating with nditer()

arr = np.array([[1,2],[3,4]])
for x in np.nditer(arr):
    print(x,end = " ")

#ndenumerate()
arr = np.array([[1,2],[3,4]])
for ind,x in np.ndenumerate(arr):
    print(ind,x)

#VIEWS AND COPIES
arr =np.array([1,2,3,4,5])
view = arr[1:3]
print(view)
view[0] = 9
print(view)
print(arr)

copy = arr[1:3].copy()
print(copy)
copy[0] = 2
print(copy)
print(arr)

#TRANSPOSE OF A MATRIX

arr = np.array([[1,2],[3,4]])
print(arr)
print(arr.transpose())

#SWAPAXES- swap 2 specific  axes of a matrix
arr = np.array([[[1,2],[3,4]]])
print(arr.shape)
swap = np.swapaxes(arr,0,1)
print(swap.shape)

#CONCATENATION
a = np.array([1,2])
b = np.array([3,4])
combine = np.concatenate((a,b))
print(combine)

a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
print(np.vstack((a,b)))
print(np.hstack((a,b)))
print(np.stack((a,b),1))

#SPLITTING THE ARRAYS
a = np.array([[1,2,3,4],[5,6,7,8]])
print(np.hsplit(a,2))
print(np.vsplit(a,2))

#REPEATING

arr = np.array([1,2,3])
print(np.repeat(arr,2))

#TILE
print(np.tile(arr,2))

#AGGREGATE FUNCTIONS
arr = np.array([1,2,3])
print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(np.min(arr))
print(np.max(arr))

print(matrix)
print(np.sum(matrix,axis = 0))

#CUMULATIVE FUNCTIONS

arr = np.array([1,2,3])
print(np.cumsum(arr))
print(np.cumprod(arr))

#CONDITIONAL BASED CHOICES
#where
arr = np.array([1,2,3])
result = np.where(arr < 2,"low","high")
print(result)
#argwhere
arr = np.array([20,35,67,12,90])
print(np.argwhere(arr>20))

mask = np.logical_and(arr>20,arr<70)
print(mask)

print(matrix)
print(np.argwhere(matrix>5))

mask2 = np.logical_and(arr>15,arr<60)
print(mask2)

mask3 = np.logical_or(arr >15,arr<70)
print(mask3)
print(arr[mask])

arr = np.array([1,2,3,4,5,6])
logic = np.logical_or(arr<4,arr>5)
print(arr[logic])

arr2 = np.array([0,1,5,0])
print(np.nonzero(arr2))

#BROADCASTING

image = np.array([[200,150],[100,250]])
brightness = image + 50
print(brightness)

#VECTORIZATION

def sqaure(x):
    return x*x
vfunc = np.vectorize(sqaure)

arr = np.array([1,2,3,4])
print(vfunc(arr))

#DEALING WITH MISSING VALUES
arr = np.array([1,2,np.nan,4])
print(arr)

print(np.isnan(arr))
a = np.array([1,np.nan,np.inf,3,5])
print(np.logical_or(np.isinf(a),np.isnan(a)))
new_a = np.nan_to_num(a)
print(new_a)
