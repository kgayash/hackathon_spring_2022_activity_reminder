# Krrish Gayash
# Activity Reminder
import os
from datetime import datetime
import pyttsx3
from tabulate import tabulate
import pandas

weekdays = ["Monday" , "Tuesday" , "Wednesday" , "Thursday" , "Friday" , "Saturday" , "Sunday"]
#My parents update my schedule in GoogleSheets which is shared with me
sheet_url = "https://docs.google.com/spreadsheets/d/1m7BOoPb2_aRMRiYg2TNdrbvh4zg7BTQt2HJ9qiZmLlQ/edit#gid=0"
url_1 = sheet_url.replace('/edit#gid=', '/export?format=csv&gid=')
data = pandas.read_csv(url_1)
#Loading schedule into a dataframe using pandas module

class Activity: # Class definition
    def __init__(self , name , start_time , end_time , day): #Initializes the variables and calls the check_time_day function 
        self.name = name
        self.start_time = start_time
        self.end_time = end_time
        self.day = day
        self.check_time_day() #Main logic is called at init itself so everything is wrapped into the class 
    def voice_box(self): #Reads out loud current activity supposed to be done, uses python text – speech module
        engine = pyttsx3.init()
        engine.say('it is' + self.name + 'time now')
        engine.runAndWait()
    def display(self): #Displays all of today's activities on the table using the tabulate module 
        print(tabulate([[self.name , self.day , self.start_time , self.end_time]] , tablefmt = "github"))
    def check_time_day(self): #This function has the main logic. 
        now = datetime.now() #It gets the current time and day using the datetime module
        current_time = (now.hour * 100) + now.minute #converting time to 24hr time to make easier to compare
        w = now.weekday()
        current_day = weekdays[int(w)] 
        if self.day == current_day: #checks if the object has current day;
            self.display() #calls display 
            if current_time > self.start_time and current_time < self.end_time:
                self.voice_box() #if the time is now, voice output
                
#Loading the schedule data into objects in a loop   
for i in range(0,len(data)):
    object1 = Activity(data['Name'][i] , data['Start Time'][i] , data['End Time'][i] , data['Day'][i])
         



