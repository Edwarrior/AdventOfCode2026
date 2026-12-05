from common.Day import *
from common.CommonCode import *

class Day2(Day):
    def __init__(self):
        super().__init__()
        self.waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
        self.totalDistance = 0

    def compute_answer(self):
        print(self.input)

        for i in range(0, len(self.input[0])):
            self.totalDistance += 1
            self.totalDistance = self.find_new_total_distance(self.input[0][i], self.totalDistance)
                
        self.set_answerOne(self.totalDistance)
        self.totalDistance = 0

        instructionsAndCount = get_list_of_unique_items_and_count(self.input[0])
        bestInstructionOrder = []
        bestInstructionOrder = list(reversed(self.waypoints))
        bestInstructionOrder.pop()
        bestInstructionOrder.insert(0,self.waypoints[0])
        print(bestInstructionOrder)

        print(instructionsAndCount)

        rearrangedInstructions = []

        bestInstructionIndex = 0
        while (len(bestInstructionOrder) != 0):
            foundInstruction = False
            for i in range(0, len(instructionsAndCount)):
                if (instructionsAndCount[i][0] == bestInstructionOrder[0]):
                    foundInstruction = True
                    rearrangedInstructions.extend([instructionsAndCount[i][0]] * instructionsAndCount[i][1])
                    bestInstructionOrder.pop(0)
                    break

            if (foundInstruction == False):
                bestInstructionOrder.pop(0)


        for i in range(0, len(rearrangedInstructions)):
            self.totalDistance += 1
            self.totalDistance = self.find_new_total_distance(rearrangedInstructions[i], self.totalDistance)


        self.set_answerTwo(self.totalDistance)


    def find_new_total_distance(self, nextInstruction, totalDistance):
        nextWaypointFound = False
        while nextWaypointFound == False:
            relativePosition = (totalDistance % 6)
            if(nextInstruction == self.waypoints[relativePosition]):
                nextWaypointFound = True
            else:
                totalDistance += 1
        return(totalDistance)