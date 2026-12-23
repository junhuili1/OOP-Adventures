slop = [4,3,13,4,5,6,7,8,98,43,4,21,4,5,76,6,3,2,1245,6,7,74,2,2,4,6,7,4,3,6,8,8,34,3,5,432,5,235,34,65,357,3456,45,6,45,7,568,56,7,45,6,4563457,8,648,568,56,546,4,5,43,6,4326,234,5,324,6,4576,54,7,6498,78,9,56,6,32,45,12,35,45,8,76,0,89,75,5,6,435,12,35]
operations = 0
while True:
    for i in range(len(slop)):
        if not i == len(slop)-1:
            if slop[i] > slop[i+1]:
                slop[i], slop[i+1] = slop[i+1], slop[i]
                operations+=1
    thing = True
    for i in range(len(slop)):
        if not i == len(slop)-1:
            if slop[i] > slop[i+1]:
                thing = False
    if thing == True:
        print(slop)
        print(operations)
        break
