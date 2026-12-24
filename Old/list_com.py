#  target = [x for x in range(1,21) if x%4 == 0]
#  print(target)

# keys =['name','age','city']
# values = ['Alice',21,'Yangon']

# my_dict = {keys[i]: values[i] for i in range (len(keys))}
# print(my_dict)

# # or


#  my_dict = {}
#  for i in range(len(keys)):
#      my_dict[keys[i]] = values[i]
# 
#      print(my_dict)

marks_for_test1 = {
    'Myanmar' : 80,
    'English' : 95,
    'Maths' : 100,
    'Bio' : 78
}

marks_1_for_final = {key:value / 2 for key,value in marks_for_test1.items() }

print(marks_1_for_final)
