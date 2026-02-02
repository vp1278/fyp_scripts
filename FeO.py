import numpy as np
import math
import matplotlib.pyplot as plt
import glob
import os
from collections import defaultdict

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

def list_duplicates(seq):
    tally = defaultdict(list)
    for i,item in enumerate(seq):
        tally[item].append(i)
    return ((key,locs) for key,locs in tally.items() if len(locs)>1)

def euclidean_distance(atom1, atom2):
    return math.sqrt((atom2[0]-atom1[0])**2+(atom2[1]-atom1[1])**2+(atom2[2]-atom1[2])**2)

mol_list_id = []
data_list = []
group_atom_id = []
atom_list = ['C','Cr','H','O','Fe']
atom_coordinates = []
path_mol = "C:/Users/vigne/Documents/5th (II)/ENG4702/test_plots/molecules.1000"
path_traj = "C:/Users/vigne/Documents/5th (II)/ENG4702/test_plots/md.lammpstrj"
path_save = "C:/Users/vigne/Documents/5th (II)/ENG4702/test_plots/Fe_cluster_"

data = open(path_mol,'r')
for line in data:
    file_list = line.split( )
    if len(file_list) == 3 and isfloat(file_list[0]) and float(file_list[0]) != 1:
        mol_list_id.append([int(file_list[0]),int(file_list[2])])
        group_atom_id.append([int(file_list[0]),int(file_list[1]),int(file_list[2])])
mol_list_id = [item for sublist in mol_list_id for item in sublist]
data.close()
#print(mol_list_id)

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

#print(data_list)

all_indices_Fe_cluster = []

for i in data_list:
    lst = i[1]
    if 'Fe' in lst and len(lst) > 10:
        Fe_id = []
        C_id = []
        Cr_id = []
        H_id = []
        O_id = []
        for j in group_atom_id:
            if j[0] == i[0]:
                if j[2] == 5:
                    Fe_id.append(j[1])
                if j[2] == 1:
                    C_id.append(j[1])
                if j[2] == 2:
                    Cr_id.append(j[1])
                if j[2] == 3:
                    H_id.append(j[1])
                if j[2] == 4:
                    O_id.append(j[1])
        all_indices_Fe_cluster.append([Fe_id,[C_id,Cr_id,H_id,O_id,Fe_id]])

#print(all_indices_Fe_cluster[0])

data = open(path_traj,'r')
for line in data:
    file_list = line.split( )
    if len(file_list) == 5 and isfloat(file_list[0]):
        atom_coordinates.append([int(file_list[0]),int(file_list[1]),float(file_list[2]),float(file_list[3]),float(file_list[4])])
data.close()
atom_coordinates.sort()
print(len(atom_coordinates))


all_Fe_distances = []
Fe2O3_counter = 0
Fe3O4_counter = 0
for i in all_indices_Fe_cluster:
    Fe_lst = []
    for j in i[0]: #Fe loop
        Fe_other_lst = []
        for t in range(5):
            Fe_other_dist_lst = []
            for k in i[1][t]: #Other loop
                ind_j = [i for i, lst in enumerate(atom_coordinates) if j in lst][0]
                ind_k = [i for i, lst in enumerate(atom_coordinates) if k in lst][0]         
                dist = euclidean_distance(atom_coordinates[ind_j][2:5],atom_coordinates[ind_k][2:5])
                if dist < 3.5 and dist > 0.2:
                    Fe_other_dist_lst.append(dist)
            '''
            if t == 3 and len(Fe_other_dist_lst)==3:
                Fe_O_Fe2O3_counter += 1
            if t == 4 and len(Fe_other_dist_lst) == 1:
                Fe_Fe_Fe2O3_counter += 1
            if t == 3 and len(Fe_other_dist_lst)==3:
                Fe_O_Fe3O4_counter += 1
            if t == 4 and len(Fe_other_dist_lst) == 2:
                Fe_Fe_Fe3O4_counter += 1
            '''
            Fe_other_lst.append(Fe_other_dist_lst)
        if len(Fe_other_lst[3]) == 3 and len(Fe_other_lst[4]) == 1:
            Fe2O3_counter += 1
        if len(Fe_other_lst[3]) == 3 and len(Fe_other_lst[4]) == 2:
            Fe3O4_counter += 1
        Fe_lst.append(Fe_other_lst)
    all_Fe_distances.append(Fe_lst)

print(len(all_Fe_distances))
print(Fe2O3_counter)
print(Fe3O4_counter)


atom_colours = ['black','green','blue','red','orange']
atom_style = ['o','v','x','D','+']
atom_legend = ['carbon','chromium','hydrogen','oxygen','iron']
plt_counter = 0
for cluster in all_Fe_distances:
    i = 0
    for Fe_atom in cluster:
        i += 1
        atom_counter = 0
        for dist in Fe_atom:
            atom_counter += 1
            plt.plot([i]*len(dist),dist,atom_style[atom_counter-1],color=atom_colours[atom_counter-1])
            plt.legend(['carbon','chromium','hydrogen','oxygen','iron'],bbox_to_anchor = (1.25, 0.5))
            plt.xlabel("Fe atom",fontsize=16)
            plt.ylabel("distance from Fe atom (A)",fontsize=16)
        plt.xticks(np.arange(0,i+1,1))
    plt_counter += 1
    plt.tight_layout()
    plt.savefig(path_save + str(plt_counter) + ".png")
    plt.clf()