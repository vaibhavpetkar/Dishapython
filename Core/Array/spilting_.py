'''
import numpy as np
arr=np.array([1,2,3,4,5,6,7,8])
newarr=np.array_split(arr,4)
print(newarr)
'''
'''
import numpy as np
arr=np.array([1,2,3,4,5,6])
newarr=np.array_split(arr,3)
print(newarr)
print(newarr[0])
print(newarr[1])
print(newarr[2])
'''
'''
#spliting 2-D arrays
import numpy as np
arr=np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12]])
print(arr)
newarr=np.array_split(arr,3)
print(newarr)
print(newarr[0][1][0])
print(newarr[1][0][1])
'''
'''
import numpy as np
arr=np.array([1,2,3,4,5,7,9])
print(arr)
'''

import numpy as np
arr=np.array([[1,2,3,4,5]])
#print(arr[2])
print(type(arr))
print(arr.ndim)
