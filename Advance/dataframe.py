'''
import pandas as pd
x=["python",'pandas']
df=pd.DataFrame(x)
print(df)


#create series from dict
import pandas as pd
mydataset={'cars':["BMW","Volvo","Ford"],
'passings':[3,7,8]
}
myvar=pd.DataFrame(mydataset)
print(myvar)


#create a dataframe from two series
import pandas as pd
data={"calories":[420,380,390],
      "duration":[50,40,45]}
myvar=pd.DataFrame(data)
print(myvar)


#locate row
import pandas as pd
data={"calories":[420,380,390],
      "duration":[50,40,45]}
df=pd.DataFrame(data)
print(df)
print(df.loc[2])


#return row0 and 1:
import pandas as pd
data={"calories":[420,380,390],
      "duration":[50,40,45]}
df=pd.DataFrame(data)
print(df.loc[[0,2]])


#named indexes
import pandas as pd
data={"calories":[420,380,390],
      "duration":[50,40,45]}
df=pd.DataFrame(data,index=["day1","day2","day3"])
print(df)


#locate named indexes
import pandas as pd
data={"calories":[420,380,390],
      "duration":[50,40,45]}
df=pd.DataFrame(data,index=["day1","day2","day3"])
print(df.loc["day2"])

#reindex:
import pandas as pd
import numpy as np
df=pd.DataFrame(np.random.randn(5,3),index=['a','c','e','f','h'],columns=['one','two','three'])
df=df.reindex(['a','b','c','d','e','f','g','h'])
print(df)
'''
