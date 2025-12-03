from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
from retrieve_summarization import generate_summarization



def scrape_the_gurdian(portal_name ,url,driver):

    try:
        driver.get(url)
    except Exception as e:
        print("Page load failed:", e)
        driver.quit()
        exit()

    driver.implicitly_wait(5)
    news_items = []

    # # --- Find all li elements inside the section ---
    cards = driver.find_elements(By.CLASS_NAME, "dcr-mwwxk")
    print(f"Found {len(cards)} li elements")

    # # --- Extract title and link ---
    for card in cards:
        try:
            link_elem = card.find_element(By.TAG_NAME, "a")
            title = link_elem.text.strip()
            link = link_elem.get_attribute("href")
            foot_elm=card.find_element(By.TAG_NAME,"footer")
            published_time=foot_elm.find_element(By.TAG_NAME,"time").text.strip()
        except:
            title = link = published_time="N/A"
        

        # EXtract description 

        try:
            try:
                driver1 = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
                driver1.set_page_load_timeout(20)  # Maximum time to wait for page load
                driver1.get(link)
    
                # Optional: wait a few seconds for JS content to load if needed
                driver1.implicitly_wait(20)  # Not strictly necessary, but can help
    
                # Scrape all <p> text
                description_text = " ".join(
                    p.text.strip()
                    for p in driver1.find_elements(By.TAG_NAME, "p")
                    if p.text.strip()
                )
            finally:
                driver1.quit()  # Ensure driver closes even if error occurs

            summarized_description=generate_summarization(portal_name,description_text)
            time.sleep(0.5)
        except:
            description_text="N/A"
            summarized_description="N/A"

        # print(portal_name, title ,link,description_text,published_time)
        
        if portal_name == 'N/A' or title == 'N/A' or link == 'N/A' or description_text == 'N/A' or published_time == 'N/A':
         pass

        news_items.append({
        "newspaper_name": portal_name,
        "title": title,
        "link": link,
        "description": description_text,
        "summarized_description":summarized_description,
        "published_time": published_time
        })

    return news_items


