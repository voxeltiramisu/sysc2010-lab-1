import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


x= np.array(range(0,500))
y = np.array(range(0,500))
z = np.sin(y*10*2*np.pi/500 )

print (z) 


plt.plot(x/500,z*5)
plt.xlabel("time(s)")
plt.ylabel("Amplitude")
plt.show()