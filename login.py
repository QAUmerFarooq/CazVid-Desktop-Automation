from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://desktop.cazvid.app/en/auth")
driver.maximize_window()
input("Press Enter to close the browser...")
import time
from time import sleep
#driver.close()
#input("enter")
#time.sleep(60)

"""title = driver.title
print(title)
assert "cazvid" in title
"""