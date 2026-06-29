'''
import pandas as pd
a=[1,4,6]
myvar=pd.Series(a)
print(myvar)


#labels
import pandas as pd
a=[1,4,6]
myvar=pd.Series(a)
print(myvar)
print(myvar[1]


#create labels
import pandas as pd
a=[1,4,7]
myvar=pd.Series(a,index=["x","y","z"])
print(myvar["y"])


#key/value object as series
import pandas as pd
calories={"day1":420,"day2":380,"daty3":390}
myvar=pd.Series(calories)
print(myvar)


import pandas as pd
calories={"day1":420,"day2":380,"daty3":390}
myvar=pd.Series(calories,index=["day1","day2"])
print(myvar)
'''



