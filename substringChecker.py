def in_array(array1, array2):
    tempList = []
    returnList = []
    for word1 in array1:
        for i in range(len(array2)):
            if word1 in array2[i]:
                tempList.append(word1)
    for word in tempList:
        if word not in returnList:
            returnList.append(word)
    
    return returnList

print(in_array(["tarp", "mice", "bull"],["lively", "alive", "harp", "sharp", "armstrong"]))

