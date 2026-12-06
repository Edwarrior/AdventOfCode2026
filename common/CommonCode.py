# CommonCode




def get_list_of_unique_items_and_count(items):

    uniqueItemsAndCount = []
    
    for i in range(len(items)):
        inUniqueItems = False
        for j in range(len(uniqueItemsAndCount)):
            if(items[i] == uniqueItemsAndCount[j][0]):
                inUniqueItems = True
                uniqueItemsAndCount[j][1] += 1
            
        if (inUniqueItems == False):
            uniqueItemsAndCount.append([items[i], 1])

    return(uniqueItemsAndCount)

    def is_out_of_range(self, value, rangeHigh, rangeLow=0):
        outOfRange = False

        if (value > rangeHigh):
            outOfRange = True
        if (value < rangeLow):
            outOfRange = True

        return outOfRange
