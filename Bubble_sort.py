li = [24,5,78,1,45,8,9,2,3,7]
for i in range (0,10,1):
    for i in range (0,9,1):
        if li[i] >= li[i+1]:
            temp = li[i]
            li[i] = li[i+1]
            li[i+1] = temp

print("Sorted list: ",li)