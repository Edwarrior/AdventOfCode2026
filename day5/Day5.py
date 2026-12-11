from common.Day import *
from common.CommonCode import *
from day5.Buttons import *
import re


class Day5(Day):
    def __init__(self):
        super().__init__()
        print(self.input)
        self.total = 0
        self.inputButtons = []
        self.displaySet = set()
        self.buttonCombinations = []

    def compute_answer(self):

        self.inputButtons = self.split_raw_input_buttons(self.input[0])

        print(self.inputButtons)


        self.solve_part_one()


        self.solve_part_two()

    def apply_button(self, display, inputButton):

        if (re.match(APPEND_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_append(display, int(inputButton[APPEND_BUTTON[NUMBER_FIRST_ID_BUTTON]]))
        if (re.match(MULTIPLY_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_multiply(display, int(inputButton[MULTIPLY_BUTTON[NUMBER_FIRST_ID_BUTTON]]))
        if (re.match(DIVIDE_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_divide(display, int(inputButton[DIVIDE_BUTTON[NUMBER_FIRST_ID_BUTTON]]))
        if (re.match(REPLACE_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_replace(display, int(inputButton[REPLACE_BUTTON[NUMBER_FIRST_ID_BUTTON]]), int(inputButton[REPLACE_BUTTON[NUMBER_SECOND_ID_BUTTON]]))
        if (re.match(OCTAL_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_octal(display)
        if (re.match(BACKSPACE_BUTTON[REGEX_ID_BUTTON], inputButton)):
            display = self.button_backspace(display)
                
        return(display)


    def button_append(self, display, number):
        if (str(display) == "0"):
            newDisplay = number
        else:
            newDisplay = int(str(display) + str(number))
        return(self.display_at_correct_size(newDisplay=newDisplay, oldDisplay=display))

    def if_display_correct_length(self, newDisplay):
        return(len(str(newDisplay)) <= 4)

    def display_at_correct_size(self, newDisplay, oldDisplay):
        if (self.if_display_correct_length(newDisplay)):
            return(newDisplay)
        else:
            return(oldDisplay)


    def button_multiply(self, display, number):
        newDisplay = display * number
        return(self.display_at_correct_size(newDisplay=newDisplay, oldDisplay=display))

    def button_divide(self, display, number):
        newDisplay = display // number
        return(newDisplay)

    def button_replace(self, display, oldNumber, newNumber):
        displayAsStr = str(display)
        newDisplay = int(displayAsStr.replace(str(oldNumber), str(newNumber)))
        return(newDisplay)

    def button_octal(self, display):
        newDisplay = int(oct(display)[2:])
        return(self.display_at_correct_size(newDisplay=newDisplay, oldDisplay=display))

    def button_backspace(self, display):
        newDisplay = 0
        if (str(display) != "0"):
            newDisplayAsStr = str(display)[:-1]
            if (len(newDisplayAsStr) != 0):
                newDisplay = int(newDisplayAsStr)

            
        return newDisplay


    def split_raw_input_buttons(self, rawInputButtons):
        inputButtons = rawInputButtons.split(' ')
        return(inputButtons)

    def if_number_in_displaySet(self, number):
            return (number in self.displaySet)

    def solve_part_one(self):

        self.displaySet.clear()
        self.total = 0
        self.buttonCombinations = []


        for i in range(len(self.inputButtons)):
            for j in range(len(self.inputButtons)):
                for k in range(len(self.inputButtons)):
                    display = 0
                    display = self.apply_button(display, self.inputButtons[i])
                    display = self.apply_button(display, self.inputButtons[j])
                    display = self.apply_button(display, self.inputButtons[k])
                    print(self.inputButtons[i] + " " + self.inputButtons[j] + " " + self.inputButtons[k] + " " + str(display))
                    self.displaySet.add(display)
                    


        for uniqueDisplay in self.displaySet:
            self.total += int(uniqueDisplay)

        self.set_answerOne(self.total)
                

    def solve_part_two(self):

        self.displaySet.clear()
        self.displaySet.add(0)
        self.total = 0
        self.button_combinations = []

        newDisplays = set()
        newDisplays.add(0)
        previousDisplays = set()



        while (True):
            noNewDisplays = True
            previousDisplays.clear()
            previousDisplays = newDisplays.copy()
            newDisplays.clear()
            
            for previousDisplay in previousDisplays:
                for i in range(len(self.inputButtons)):

                    newDisplay = self.apply_button(previousDisplay, self.inputButtons[i])

                    if (self.if_number_in_displaySet(newDisplay)):
                        pass
                        # previously added to displaySet
                    else:
                        noNewDisplays = False
                        self.displaySet.add(newDisplay)
                        newDisplays.add(newDisplay)

            if(noNewDisplays == True):
                break




        for uniqueDisplay in self.displaySet:
            self.total += int(uniqueDisplay)



        self.set_answerTwo(self.total)



            