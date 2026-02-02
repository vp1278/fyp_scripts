import numpy as np
import math
import matplotlib.pyplot as plt
import glob
import os
from collections import defaultdict
import matplotlib as mpl
mpl.rc('font',family='Times New Roman')

count_total = []
theta_2 = []
atom_list = ['C','Cr','H','O','Fe']
path = "C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/Deg2Theta.xrd"
path_save = "C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/xrd"

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

data = open(path,'r')
for line in data:
    file_list = line.split( )
    if len(file_list) == 4 and isfloat(file_list[0]):
        count_total.append(float(file_list[3]))
        theta_2.append(float(file_list[1]))

data.close()

plt.plot(theta_2,count_total)
plt.xlim(20,70)
plt.ylabel("Normalised intensity (a.u.)")
plt.xlabel("2\u03B8")
#plt.ylim(0,0.025)

plt.xticks(np.arange(20,71,5))
plt.show()