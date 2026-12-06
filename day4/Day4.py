from common.Day import *
from common.CommonCode import *

class Day4(Day):
    def __init__(self):
        super().__init__()
        self.instructions = []
        self.questionMark = '?'
        self.totalInstructionCount = 0
        

    def compute_answer(self):
        print(self.input)
        self.solve_part_one()

        print(self.instructions)

        self.solve_part_two()
        

    def solve_part_one(self):


        for barcodeRow in range(len(self.input)):
            self.findInstruction(barcode=self.input[barcodeRow])

        self.set_answerOne(self.totalInstructionCount)
                

    def findInstruction(self, barcode):


        if (barcode == ""):
            self.totalInstructionCount += 1
            return

        currentInstruction = ""        
        instructionPassed = False
        while (instructionPassed == False):
            currentInstruction = currentInstruction + barcode[len(currentInstruction)] 
            instructionPassed = self.test_instruction(barcode, currentInstruction)


        self.totalInstructionCount += len(currentInstruction)


        # try instruction function
        # if success then add currentInstruction length to instruction count
        # otherwise add the next furthest barcode element from the back







        # while (True):
        #     instructionChanged = False
        #     for barcodeCharacterIndex in range(len(barcode)):
        #         if ((currentInstruction[barcodeCharacterIndex % len(currentInstruction)] == barcode[barcodeCharacterIndex]) or (barcode[barcodeCharacterIndex] == self.questionMark)):
        #             print("IsSameOrBarcodeCharIsQMark - " + str(barcode[barcodeCharacterIndex]))
        #         else:
        #             if (currentInstruction[barcodeCharacterIndex % len(currentInstruction)] == self.questionMark):
        #                 currentInstruction = currentInstruction[:(barcodeCharacterIndex % len(currentInstruction))] + barcode[barcodeCharacterIndex] + currentInstruction[(barcodeCharacterIndex % len(currentInstruction))+1:]
        #                 print("ChangedInstructionCharFromQMarkTo - " + str(barcode[barcodeCharacterIndex]))
        #             else:
        #                 print("IsNotSame - " + str(barcode[barcodeCharacterIndex]))
        #                 instructionChanged = True # add the non-conforming character and re-run
        #                 currentInstruction += barcode[barcodeCharacterIndex]
                        

        #     if (instructionChanged == False):
        #         break


        # self.instructions.append([currentInstruction])

    def test_instruction(self, barcode, instruction):

        testPassed = True
        for barcodeCharacterIndex in range(len(barcode)):
            instructionIndex = barcodeCharacterIndex % len(instruction)
            if (barcode[barcodeCharacterIndex] != self.questionMark):
                if (barcode[barcodeCharacterIndex] != instruction[instructionIndex]):
                    if (instruction[instructionIndex] == self.questionMark):
                        instruction = instruction[:instructionIndex] + barcode[barcodeCharacterIndex] + instruction[instructionIndex + 1:]
                    else:
                        testPassed = False
        
        return (testPassed)


        
    def solve_part_two(self):
        self.totalInstructionCount = 0
        bigBarcode = ""

        for barcodeRow in range(len(self.input)):
            bigBarcode = bigBarcode + self.input[barcodeRow]


        self.findInstruction(barcode=bigBarcode)

        self.set_answerTwo(self.totalInstructionCount)

