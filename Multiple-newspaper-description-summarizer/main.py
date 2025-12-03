# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from amarsomy import scrape_amadershomoy
# from bhorer_kagoj import scrape_bhorerkagoj
# from ittefaq import scrape_ittefaq
# from samakal import scrape_samakal
# from  save_news import save_news_to_db
# from database import SessionLocal,insert_database
# from model import LatestNews


# def scrap_and_summarize():
#     portal_name1 = "Dainik Amader Shomoy"
#     url1 = "https://www.dainikamadershomoy.com/latest/all"
#     portal_name2="Bhorer Kagoj"
#     url2="https://www.bhorerkagoj.com/latest"
#     portal_name3="Ittefaq"
#     url3="https://www.ittefaq.com.bd/latest-news"
#     portal_name4="Samakal"
#     url4="https://samakal.com/latest/news"

#     all_news_list=[]

#     try:
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#         list_=scrape_amadershomoy(portal_name1,url1,driver)
#         all_news_list.append(list_)
#         driver.quit()
#     except Exception as e:
#         print(f"Error found as {e}")

#     try:
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#         list_=scrape_bhorerkagoj(portal_name2,url2,driver)
#         all_news_list.append(list_)
#         driver.quit()
#     except Exception as e:
#         print(f"Error found as {e}")
    
#     try:
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#         list_=scrape_ittefaq(portal_name3,url3,driver)
#         all_news_list.append(list_)

#         driver.quit()
#     except Exception as e:
#         print(f"Error found as {e}")
#     try:
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
#         list_=scrape_samakal(portal_name4,url4,driver)
#         all_news_list.append(list_)
#         driver.quit()
#     except Exception as e:
#         print(f"Error found as {e}")
    
#     db = SessionLocal()
#     # Get the last inserted row based on id (primary key)
#     last_row = db.query(LatestNews).order_by(LatestNews.id.desc()).first()

#     if last_row:
#         scrape_id = last_row.scrape_id+1
#     else:
#         scrape_id = 1
    
#     for list_dict in all_news_list:
#             save_news_to_db(list_dict,scrape_id) 

#     insert_database(scrape_id)        

# if __name__ == "__main__":
#     scrap_and_summarize()



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from amarsomy import scrape_amadershomoy
from bhorer_kagoj import scrape_bhorerkagoj
from ittefaq import scrape_ittefaq
from samakal import scrape_samakal
from bbc_scraper import scrape_BBC
from gurdian_scrapper import  scrape_the_gurdian
from aljazeera_scrapper import scrape_aljazeera
from save_news import save_news_to_db
from database import SessionLocal, insert_database
from model import LatestNews


def scrap_and_summarize():

    portals = [
        ("Dainik Amader Shomoy", "https://www.dainikamadershomoy.com/latest/all", scrape_amadershomoy),
        ("Bhorer Kagoj",        "https://www.bhorerkagoj.com/latest",             scrape_bhorerkagoj),
        ("Ittefaq",             "https://www.ittefaq.com.bd/latest-news",         scrape_ittefaq),
        ("Samakal",             "https://samakal.com/latest/news",                scrape_samakal),
        ("BBC",                "https://www.bbc.com/",                            scrape_BBC),
        ("The Gurdian",        "https://www.theguardian.com/international",       scrape_the_gurdian),
        ("Aljazeera",          "https://www.aljazeera.com/",                      scrape_aljazeera)
        
    ]

    # -----------------------
    # Create Headless Driver
    # -----------------------
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-background-timer-throttling")
    chrome_options.add_argument("--disable-backgrounding-occluded-windows")
    chrome_options.add_argument("--disable-renderer-backgrounding")
    chrome_options.add_argument("--remote-debugging-port=9222")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )


   

    all_news_list = []

    for portal_name, url, scraper_function in portals:
        try:
            news_list = scraper_function(portal_name, url, driver)
            all_news_list.append(news_list)
        except Exception as e:
            print(f"Error scraping {portal_name}: {e}")

    driver.quit()

    # ------------------------
    # INSERT INTO DATABASE
    # ------------------------
    db = SessionLocal()

    # Get last scrape id
    last_row = db.query(LatestNews).order_by(LatestNews.id.desc()).first()
    scrape_id = last_row.scrape_id + 1 if last_row else 1

    # Save each news list to db
    for news_list in all_news_list:
        save_news_to_db(news_list, scrape_id)

    insert_database(scrape_id)
    print(f"All scraping completed successfully with scrape_id = {scrape_id}")


if __name__ == "__main__":
    scrap_and_summarize()
