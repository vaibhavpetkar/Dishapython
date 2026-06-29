'''
import numpy as np
arr=np.array([[[[42,1,2,3,4,5]]]])
print(arr)
print(arr.ndim)
'''
'''
import numpy as np
arr=np.array([[[1,2,3,4,5]]])
print(arr)
print(arr.ndim)
'''
'''
import numpy as np
arr=np.array([[1,2,3],[4,5,6],[3,4,5]])
print(arr)
print(arr.ndim)


import numpy as np
arr=np.array([[[1,2,3,4,5,6],[4,5,6,7,8,9]],[[1,2,3,4,5,6],[3,4,5,6,7,87]]])
print(arr[0,1,3])
print(arr)
print(arr.ndim)


import numpy as np1
a=np1.array(42)
b=np1.array([1,2,3,4,5])
c=np1.array([[1,2,3,]])
d=np1.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

#searching arrays
import numpy as np
arr=np.array([1,2,3,4,5,4,4,4])
x=np.where(arr==4)
print(x)


import numpy as np
arr=np.array([1,2,3,4,56,6,5,7,10])
#print(np.where(arr==1)
x=np.where(arr%2==0)
print(arr[x])
'''
