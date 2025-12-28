from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import pandas as pd
from datetime import datetime
import os
import sys

application_path = os.path.abspath(os.getcwd())
website = "https://www.thesun.co.uk/"
path = "C:/Users/SS38/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe"
options = Options()
# options.headless = True
options.add_argument("--headless=new")
service=Service(executable_path=path)
driver =webdriver.Chrome(service=service, options=options)
driver.get(website)

current_date = datetime.now()
timestamp = current_date.strftime("%d-%m-%Y")

titles = []
subtitles = []
links = []

containers = driver.find_elements(by="xpath", value='//div[@class="story__copy-container"]')
for container in containers:
    title =  container.find_element(by="xpath", value="./a/p[@class='story__kicker']").text
    subtitle = container.find_element(by="xpath", value="./a/h3[@class ='story__headline']").text
    link = container.find_element(by="xpath", value="./a").get_attribute("href")

    titles.append(title)
    subtitles.append(subtitle)
    links.append(link)

frame = pd.DataFrame(
    {
        "Title": titles,
        "Subtitle": subtitles,
        "Link": links
    }
)

filename = f'NewsData_{timestamp}.csv'
app_path = os.path.join(application_path, filename)
frame.to_csv(app_path)

driver.quit()