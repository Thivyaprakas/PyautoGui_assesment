import pyautogui 
import time
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1.5
from datetime import datetime

#open the edge browser and launch the website
pyautogui.hotkey('win', 's')
time.sleep(2)
pyautogui.typewrite('edge')
pyautogui.press('enter') 
# open a new tab and launch the url
pyautogui.hotkey('ctrl', 't')
pyautogui.typewrite('https://www.accuweather.com/en/in/chennai/206671/weather-forecast/206671')
pyautogui.press('enter')
# wait for the page to load
time.sleep(5)   
#copy the content of the page
pyautogui.hotkey('ctrl', 'a')
#open the excel sheet
pyautogui.hotkey('ctrl', 'c')
pyautogui.hotkey('win', 's')
time.sleep(2)   
pyautogui.typewrite('excel')
pyautogui.press('enter')
#click enter to close the pop up
time.sleep(2)
pyautogui.press('enter')
#click enter to open a blanl excel sheet
pyautogui.press('enter')
#crerate 3 columns in the excel sheet with the following headings: Date, fetched info ,comments
pyautogui.typewrite("Date")
pyautogui.hotkey('tab')
pyautogui.typewrite("Fetched Info")
pyautogui.hotkey('tab')
pyautogui.typewrite("Comments")
#enter the values in the first row of the excel sheet
#go to next row
pyautogui.hotkey('enter')
#fetch the current date and time and paste it in the first column of the excel sheet
pyautogui.typewrite(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
#paste the copied content in the second column of the excel sheet
pyautogui.hotkey('tab')
pyautogui.hotkey('ctrl', 'v')
time.sleep(5)
#typewrite "fetched successfully" in the third column of the excel sheet
#press left arrow key to go to the third column
pyautogui.press('right')
time.sleep(2)
pyautogui.typewrite("weather information fetched successfully")
#save the excel sheet with the name "daily_report_date.xlsx" in the desktop
pyautogui.hotkey('ctrl', 's')
time.sleep(2)
#take screenshot of the excel sheet and save it in the desktop with the name "daily_report_date.png"
screenshot = pyautogui.screenshot()
screenshot.save("daily_report_" + datetime.now().strftime("%Y-%m-%d") + ".png") 
#choose computer and then desktop as the location to save the file
#click right arrow key once
pyautogui.press('right')
#down one time and right one, click enter
pyautogui.press('down')
pyautogui.press('right')
pyautogui.press('enter')
pyautogui.typewrite("daily_report_" + datetime.now().strftime("%Y-%m-%d") + ".xlsx") 
pyautogui.press('enter')
#click right arrow key
pyautogui.press('right')
pyautogui.press('enter')