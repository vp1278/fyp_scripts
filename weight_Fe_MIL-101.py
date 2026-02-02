f = open("C:/Users/vigne/Documents/5th (II)/ENG4702/porosity/400K.txt",'r')
i = 0
mol_C = []
mol_Cr = []
mol_H = []
mol_O = []
for line in f:
    file_list = line.split( )
    if float(file_list[1]) == 1:
        mol_C.append('C')
    if float(file_list[1]) == 2:
        mol_Cr.append('Cr')
    if float(file_list[1]) == 3:
        mol_H.append('H')
    if float(file_list[1]) == 4:
        mol_O.append('O')
    
#print(len(mol_C))
#print(len(mol_Cr))
#print(len(mol_H))
#print(len(mol_O))
mass_c = (len(mol_C)/(6.022*10**23))*12
mass_cr = (len(mol_Cr)/(6.022*10**23))*52
mass_H = (len(mol_H)/(6.022*10**23))*1
mass_O = (len(mol_O)/(6.022*10**23))*16
mass_tot = mass_c + mass_cr + mass_H + mass_O
print(mass_tot)

mass_single_fe = ((363)/(6.022*10**23))*55.845
print((mass_single_fe/(mass_tot+mass_single_fe))*100)


