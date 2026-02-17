import array

first_array = array.array('i',[1 ,2 ,3 ,4 ,5])
print(first_array[2])

first_array.append(6)
print(first_array)

first_array.insert(0,0)
print(first_array)

first_array.extend([7,8])
print(first_array)

liste = [9 ,10]
first_array.fromlist(liste)
print(first_array)

first_array.remove(10)
print(first_array)

first_array.pop()
print(first_array)

print(first_array.index(5))

first_array.reverse()
print(first_array)

print(first_array.buffer_info())
print(first_array.count(0))

print(first_array.tobytes())
print(first_array.tolist())
print(first_array[2:5])
