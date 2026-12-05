from abc import ABC, abstractmethod


class Day(ABC):
    @abstractmethod
    def __init__(self):
        self.answerOne = ""
        self.answerTwo = ""
        self.input = ""

    def get_answerOne(self):
        return self.answerOne

    def get_answerTwo(self):
        return self.answerTwo

    def set_answerOne(self, answerOne):
        self.answerOne = answerOne

    def set_answerTwo(self, answerTwo):
        self.answerTwo = answerTwo

    def set_input(self, input):
        self.input = input
        
    @abstractmethod
    def compute_answer(self):
        print("This method must be implemented in the inherited class")
        