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
#path = "C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/molecules.1000"
path = "C:/Users/vigne/Documents/5th (II)/2000K_500ps (end)/molecules.1000"
#save_path = "C:/Users/vigne/Documents/5th (II)/ENG4702/MIL-101-Cr-Fe/Fe_l/molcount.png"
group_atom_id = []
data = open(path,'r')


for line in data:
    file_list = line.split( )
    if len(file_list) == 3 and isfloat(file_list[0]) and float(file_list[0]) != 1:
        mol_list_id.append([int(file_list[0]),int(file_list[2])])
        group_atom_id.append([int(file_list[0]),int(file_list[1])])
mol_list_id = [item for sublist in mol_list_id for item in sublist]
#print(mol_list_id)

def list_duplicates(seq):
    tally = defaultdict(list)
    for i,item in enumerate(seq):
        tally[item].append(i)
    return ((key,locs) for key,locs in tally.items() if len(locs)>1)

indices = sorted(list_duplicates(mol_list_id))
#print(indices)
del indices[0]
del indices[0]
del indices[0]
del indices[0]
del indices[0]

for i in indices:
    index_list = i[1]
    index_list = [x+1 for x in index_list]
    res_list = [mol_list_id[k] for k in index_list]
    mol_list = []
    for j in res_list:
        mol_list.append(atom_list[j-1])
    data_list.append([i[0],sorted(mol_list)])

count_H2O = 0
count_CO2 = 0
count_CO = 0
count_H2 = 0
indices_H2O = []
indices_CO2 = []
indices_CO = []
indices_H2 = []

for i in data_list:
    lst = i[1]
    if lst == ['H','H','O']:
        count_H2O = count_H2O + 1
        for j in group_atom_id:
            if j[0] == i[0]:
                indices_H2O.append(j[1])
    if lst == ['C','O','O']:
        count_CO2 = count_CO2 + 1
        for j in group_atom_id:
            if j[0] == i[0]:
                indices_CO2.append(j[1])
    if lst == ['H','H']:
        count_H2 = count_H2 + 1
        for j in group_atom_id:
            if j[0] == i[0]:
                indices_H2.append(j[1])
    if lst == ['C','O']:
        count_CO = count_CO + 1
        for j in group_atom_id:
            if j[0] == i[0]:
                indices_CO.append(j[1])

print(count_CO)  
print(count_H2O)
print(count_CO2)
print(count_H2)
print(len(indices_CO))  
print(len(indices_H2O))
print(len(indices_CO2))
print(len(indices_H2))

with open(r"C:/Users/vigne/Documents/5th (II)/ENG4702/scripts/indices.txt",'w') as fp:
    for item in indices_CO:
        fp.write("%s " % item)
        fp.write("\n")
    for item in indices_H2O:
        fp.write("%s " % item)
        fp.write("\n")
    for item in indices_CO2:
        fp.write("%s " % item)
        fp.write("\n")
    for item in indices_H2:
        fp.write("%s " % item)
        fp.write("\n")
    print('Done')