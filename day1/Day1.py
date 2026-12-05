from common.Day import *
from common.CommonCode import *

class Day1(Day):
    def __init__(self):
        super().__init__()

    def compute_answer(self):
        # print(self.input)

        items = []

        # for i in range(len(self.input)):
        #     inItems = False
        #     for j in range(len(items)):
        #         if(self.input[i] == items[j][0]):
        #             inItems = True
        #             items[j][1] += 1
                
        #     if (inItems == False):
        #         items.append([self.input[i], 1])
        items = get_list_of_unique_items_and_count(self.input)
        
        while True:
            swapped = False
            for i in range(len(items)-1):
                
                if (items[i][1] < items[i+1][1]):
                    swapItem = items[i]
                    items[i] = items[i+1]
                    items[i+1] = swapItem
                    swapped = True
            if(swapped == False):
                break

        self.set_answerOne(int(items[0][0])*int(items[1][0])*int(items[2][0]))

        self.set_answerTwo(int(items[len(items)-1][0])*int(items[len(items)-2][0])*int(items[len(items)-3][0]))

        print(items)
        print("computed!")
        