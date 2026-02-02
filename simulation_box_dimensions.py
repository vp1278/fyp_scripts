import numpy as np
import matplotlib.pyplot as plt
import glob
import os
import matplotlib as mpl

def sim_box_dim(fe_file,temp):
    path = "C:/Users/vigne/Documents/5th (II)/ENG4702/MIL-101-Cr-Fe/Fe_gases_removed/" + fe_file + "/" + temp + "/md.lammpstrj/"
    data = open(path,'r')
    i = 0
    sim_box = []
    for line in data:
        file_list = line.split( )
        if i == 5 or i ==6 or i == 7:
            sim_box.append(float(file_list[0]),float(file_list[1]))
    data.close()
    print(sim_box)

sim_box_dim("Fe_0","300K")
