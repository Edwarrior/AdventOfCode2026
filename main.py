import sys
from common.ChallengeGrabber import *
from day1.Day1 import *
from day2.Day2 import *
from day3.Day3 import *
from day4.Day4 import *
from day5.Day5 import *

def print_argument_error_message():
    print("Error: int argument expected, corresponding to challenge day")
    
def compute_cookie_argument():
    if (len(sys.argv) >= 3):
        challengeGrabber.set_cookie(sys.argv[2])
    else:
        print("Error: cookie expected, get from chrome request")
    
#main
day = None
challengeGrabber = ChallengeGrabber()

compute_cookie_argument()

if (len(sys.argv) >= 2):
    if (sys.argv[1]) == "1":
        day = Day1()
        challengeGrabber.set_day("1")
    elif (sys.argv[1]) == "2":
        day = Day2()
        challengeGrabber.set_day("2")
    elif (sys.argv[1]) == "3":
        day = Day3()
        challengeGrabber.set_day("3")
    elif (sys.argv[1]) == "4":
        day = Day4()
        challengeGrabber.set_day("4")
    elif (sys.argv[1]) == "5":
        day = Day5()
        challengeGrabber.set_day("5")


    else:
        print_argument_error_message()
else:
    print_argument_error_message()


challengeGrabber.compute_challenge_input()
day.set_input(challengeGrabber.get_challenge_input())

day.compute_answer()

print("Answer 1 = " + str(day.get_answerOne()))
print("Answer 2 = " + str(day.get_answerTwo()))