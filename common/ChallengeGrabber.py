import urllib.request
import requests as r

class ChallengeGrabber():
    day = ""
    cookie = ""
    partialUrl = "https://adventofcode.com/2026/day//input"
    dayIndex = 34
    challenge_input = "Error"

    def __init__(self):
        pass

    def set_day(self, day):
        self.day = day

    def set_cookie(self, cookie):
        self.cookie = cookie

    def compute_challenge_input(self):
        headers = {'Cookie': self.cookie}
   
        url = self.partialUrl[:self.dayIndex] + self.day + self.partialUrl[self.dayIndex:]


        # response = r.get(url, headers=headers)
        f = open("input.txt")
        textFileRead = f.read()


        # self.challenge_input = response.text.split('\n')
        self.challenge_input = textFileRead.split('\n')
        print("This element has been removed - " + self.challenge_input.pop()) #remove empty element



    def get_challenge_input(self):
        return(self.challenge_input)
