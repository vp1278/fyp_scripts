import pyscal as pc
import os
import pyscal.traj_process as ptp
import matplotlib.pyplot as plt
import numpy as np

trajfile = "md.lammpstrj"
files = ptp.split_trajectory(trajfile)



def calculate_q6_cluster(file, cutoff_q6 = 0.5, format="lammps-dump"):
    sys = pc.System()
    sys.read_inputfile(file, format=format)
    sys.find_neighbors(method="cutoff", cutoff=0)
    sys.calculate_q(6)
    def condition(atom):
        return atom.get_q(6) > cutoff_q6
    sys.cluster_atoms(condition)
    atoms = sys.atoms
    clusters = [atom.cluster for atom in atoms if atom.cluster != -1]
    unique_clusters, counts = np.unique(clusters, return_counts=True)
    return counts
'''
q6clusters = [calculate_q6_cluster(file) for file in files]
plt.plot(range(len(q6clusters)), [len(x) for x in q6clusters], 'o-')
plt.xlabel("Time slice")
plt.ylabel("number of unique clusters")
plt.show()
'''
def calculate_neighbors(file, format="lammps-dump"):
    sys = pc.System()
    sys.read_inputfile(file, format=format)
    return sys.find_neighbors(method="cutoff", cutoff=0)

q6clusters = [calculate_neighbors(file) for file in files]
print(q6clusters)
