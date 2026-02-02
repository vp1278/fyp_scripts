import string
import numpy as np
import matplotlib.pyplot as plt
import glob
import os
from collections import defaultdict
#300K-62.5ps
#200-1000K-400ps
#1000-1500K-250ps
#1500-2000K-250ps

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

mol_list_id = []
data_list = []
atom_list = ['C','Cr','H','O','Fe']
path_indices = "C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/indices.txt"
path_lmp = "C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/go.lmp"

atom_id = []
lmp_list = []
string_list = []

data = open(path_indices,'r')
for line in data:
    file_list = line.split( )
    atom_id.append(int(file_list[0]))
data.close()
print(atom_id)
data = open(path_lmp,'r')
print(len(atom_id))
i = 0
for line in data:
    file_list = line.split( )
    if i < 19 and i > -1:
        if i == 2:
            file_list[0] = int(((int(file_list[0])*2)-len(atom_id)-len(atom_id))/2)
        string_list.append(file_list)
    if (len(file_list) == 9 and isfloat(file_list[0])) or (len(file_list) == 4 and isfloat(file_list[0]) and isfloat(file_list[3])):
                        
        if float(file_list[0]) in atom_id:
            continue
        else:
            file_list = [float(x) for x in file_list]
            file_list[0] = int(file_list[0])
            if len(file_list) == 9:
                file_list[1] = int(file_list[1])
           
            lmp_list.append(file_list)
    i += 1
print(string_list)
print(len(lmp_list)) 
print(len(atom_id)) 
with open(r"C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/go_new.lmp",'w') as fp:
    count = 0
    for item in string_list:
        for j in item:
            fp.write("%s " % j)
        fp.write("\n")
    for item in lmp_list:
        if count == (len(lmp_list)/2):
            fp.write(" ")
            fp.write("\n")
            fp.write("Velocities")
            fp.write("\n")
            fp.write(" ")
            fp.write("\n")
        for j in item:
            fp.write("%s " % j)
        fp.write("\n")
        count += 1
    print('Done')