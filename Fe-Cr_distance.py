from audioop import avg
import numpy as np
import math
import matplotlib.pyplot as plt
import glob
import os
from collections import defaultdict
from statistics import mean

#remove atom types: C, H, O from md.lammpstrj
#list: Cr and Fe atoms in md.lammpstrj
#calculate distance for each Fe atom to all other Cr atoms
#find nearest distance for each Fe atom
#take average of all nearest distances
#repeat for all md.lammpstrj at various times

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

def euclidean_distance(atom1, atom2):
    return math.sqrt((atom2[0]-atom1[0])**2+(atom2[1]-atom1[1])**2+(atom2[2]-atom1[2])**2)

mol_list = []
atom_list = ['C','Cr','H','O','Fe']
path_traj = "C:/Users/vigne/Documents/5th (II)/ENG4702/test_plots/md.lammpstrj"

data = open(path_traj,'r')
for line in data:
    file_list = line.split( )
    if len(file_list) == 5 and isfloat(file_list[0]) and (int(file_list[1]) == 2 or int(file_list[1]) == 5):
        mol_list.append([int(file_list[1]),float(file_list[2]),float(file_list[3]),float(file_list[4])])
data.close()

Fe_Cr_dist = []
for atom in mol_list:
    if atom[0] == 5:
        all_dist = []
        for Cr_atom in mol_list:
            if Cr_atom[0] == 2:
                all_dist.append(euclidean_distance(atom[1:4],Cr_atom[1:4]))
        Fe_Cr_dist.append(min(all_dist))

avg_Fe_Cr_dist = mean(Fe_Cr_dist)
print(avg_Fe_Cr_dist)