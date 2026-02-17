import numpy as np

my_array = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])

new_array = np.insert(my_array ,3 ,[[13,14,15,16]] ,axis=0)
new_array = np.insert(new_array ,0 ,[[0,0,0,0]],axis=1)
new_array = np.append(new_array ,[[100 ,101 ,102 ,103 ,104]],axis=0)
new_array = np.append(new_array , [[10 ,11 ,12 ,13 ,14 ]] ,axis=0)
new_array = np.delete(new_array,0,axis=1)
print(new_array)