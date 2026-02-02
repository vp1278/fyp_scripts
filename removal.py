import numpy as np
import math
import matplotlib.pyplot as plt
import glob
import os
from collections import defaultdict

path = "C:/Users/vigne/Documents/5th (II)/ENG4702/MIL-101-Cr-Fe/Fe_gases_removed/Fe_0/2000K/md_last.lammpstrj"

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

data_Cr_list = []
data_Fe_list = []
data = open(path,'r')
for line in data:
    file_list = line.split( )
    if len(file_list) == 5 and isfloat(file_list[0]) and (int(file_list[1]) == 2 or int(file_list[1]) == 5):
        if int(file_list[1]) == 2:
            data_Cr_list.append([int(file_list[0]),int(file_list[1]),float(file_list[2]),float(file_list[3]),float(file_list[4])])
            
        else:
            data_Fe_list.append([int(file_list[0]),int(file_list[1]),float(file_list[2]),float(file_list[3]),float(file_list[4])])

data.close()
print(len(data_Cr_list))
print(len(data_Fe_list))

with open(r"C:/Users/vigne/Documents/5th (II)/ENG4702/MIL-101-Cr-Fe/Fe_gases_removed/Fe_0/2000K/md_Cr.lammpstrj",'w') as fp:

    for item in data_Cr_list:
        for j in item:
            fp.write("%s " % j)
        fp.write("\n")
    print('Done')