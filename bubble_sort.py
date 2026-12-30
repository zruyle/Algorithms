list = [25, 21, 22, 24, 23, 27, 26]
last_element_index = len(list)-1
print(0,list)
for idx in range(last_element_index):
    if list[idx] > list[idx+1]:
        list[idx],list[idx+1] = list[idx+1],list[idx]
    print(idx+1,list)


'''
RESULT:
0 [25, 21, 22, 24, 23, 27, 26]
1 [21, 25, 22, 24, 23, 27, 26]
2 [21, 22, 25, 24, 23, 27, 26]
3 [21, 22, 24, 25, 23, 27, 26]
4 [21, 22, 24, 23, 25, 27, 26]
5 [21, 22, 24, 23, 25, 27, 26]
6 [21, 22, 24, 23, 25, 26, 27]
'''