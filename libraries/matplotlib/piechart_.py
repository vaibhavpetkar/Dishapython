'''
import matplotlib.pyplot as plt
import numpy as np
y=np.array([35,25,25,15])
mylabels=["appla","banana","cherry","dates"]
plt.pie(y,labels=mylabels,startangle=90)
plt.show()


import matplotlib.pyplot as plt
import numpy as np
y=np.array([35,25,25,15])
mylabels=["appla","banana","cherry","dates"]
myexplode=[0,0.2,0,0]
plt.pie(y,labels=mylabels,explode=myexplode)
plt.show()


import matplotlib.pyplot as plt
import numpy as np
y=np.array([35,25,25,15])
mylabels=["appla","banana","cherry","dates"]
mycolors=["red","green","maroon","blue"]
plt.pie(y,labels=mylabels,colors=mycolors)
plt.legend(title="Four Fruits:",loc="upper right")
plt.show()
'''