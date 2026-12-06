from common.Day import *
from common.CommonCode import *

class Day3(Day):
    tree = '#'
    
    def __init__(self):
        super().__init__()
        self.totalTreeSquares = 0
        self.totalTrees = 0
        

    def compute_answer(self):
        print(self.input)
        self.solve_part_one()

        self.solve_part_two()
        
    def solve_part_two(self):
        self.totalTreeSquares = 0

        self.find_tree_pairs_and_squares_in_region(0, 0, len(self.input)-1, len(self.input[0])-1)

        print("self.totalTrees " + str(self.totalTrees))
        
        self.set_answerTwo(self.totalTreeSquares)


    def find_tree_pairs_and_squares_in_region(self, initialRow, initialColumn, finalRow, finalColumn, firstTree=True):
        finalRow = len(self.input)
        finalColumn = len(self.input[0])
        
        firstTreeRow = 0
        firstTreeColumn = 0    

        if (firstTree == False):
            firstTreeRow = initialRow
            firstTreeColumn = initialColumn
            initialColumn += 1 # should not check the same square or below as a confirmed tree


        for currentRow in range(initialRow, finalRow):
            for currentColumn in range(initialColumn, finalColumn):
                if(self.input[currentRow][currentColumn] == self.tree):
                    if (firstTree == True):
                        self.totalTrees += 1
                        self.find_tree_pairs_and_squares_in_region(initialRow=currentRow, initialColumn=currentColumn, finalRow=finalRow, finalColumn=finalColumn, firstTree=False)
                    else:
                        # We've found our second tree! Now we need to check if there are two more based on the distance between the two
                        secondTreeRow = currentRow
                        secondTreeColumn = currentColumn
                        
                        treePairDistanceRow =  secondTreeRow - firstTreeRow
                        treePairDistanceColumn = secondTreeColumn - firstTreeColumn

                        testThirdTreeRow = firstTreeRow + treePairDistanceColumn
                        testThirdTreeColumn = firstTreeColumn - treePairDistanceRow

                        testFourthTreeRow = secondTreeRow + treePairDistanceColumn
                        testFourthTreeColumn = secondTreeColumn - treePairDistanceRow
                        
                        if(self.is_out_of_range(testThirdTreeRow, rangeHigh=finalRow-1) == False):
                            if(self.is_out_of_range(testThirdTreeColumn, rangeHigh=finalColumn-1) == False):
                                if(self.is_out_of_range(testFourthTreeRow, rangeHigh=finalRow-1) == False):
                                    if(self.is_out_of_range(testFourthTreeColumn, rangeHigh=finalColumn-1) == False):
                            
                                        if (self.input[testThirdTreeRow][testThirdTreeColumn] == self.tree):
                                            #Third tree found!
                                            if (self.input[testFourthTreeRow][testFourthTreeColumn] == self.tree):
                                                #Fourth tree found!
                                                self.totalTreeSquares += 1



    def is_out_of_range(self, value, rangeHigh, rangeLow=0):
        outOfRange = False

        if (value > rangeHigh):
            outOfRange = True
        if (value < rangeLow):
            outOfRange = True

        return outOfRange            

        
    def solve_part_one(self):
        self.totalTreeSquares = 0
        columnCount = len(self.input[0])-1
        rowCount = len(self.input)-1

        for currentRow in range(len(self.input)):
            for currentColumn in range(len(self.input[currentRow])):
                if(self.input[currentRow][currentColumn] == self.tree):
                    for currentTestColumn in range(currentColumn+1, len(self.input[currentRow])):
                        if (self.input[currentRow][currentTestColumn] == self.tree):
                            treeDistance = currentTestColumn - currentColumn 
                            if ((self.is_out_of_range(currentColumn + treeDistance, columnCount) == False) and (self.is_out_of_range(currentRow + treeDistance, rowCount) == False)):
                                
                                if (self.input[currentRow+treeDistance][currentColumn] == self.tree):
                                    if (self.input[currentRow+treeDistance][currentColumn+treeDistance] == self.tree):
                                        self.totalTreeSquares += 1

        
        self.set_answerOne(self.totalTreeSquares)

        
