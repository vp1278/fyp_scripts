f = open("C:/Users/vigne/Documents/5th (II)/ENG4702/go.lmp",'r')
i = 0
data_list = []

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

for line in f:
    file_list = line.split( )
    if len(file_list) == 5 and isfloat(file_list[0]):
       
        data_list.append([file_list[0],file_list[1],0,file_list[2],file_list[3],file_list[4]])

with open(r"C:/Users/vigne/Documents/5th (II)/ENG4702/go_new.lmp",'w') as fp:
    for item in data_list:
        for j in item:
            fp.write("%s " % j)
        fp.write("\n")
    print('Done')