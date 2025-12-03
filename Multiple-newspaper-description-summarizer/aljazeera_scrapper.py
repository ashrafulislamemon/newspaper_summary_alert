from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
from retrieve_summarization import generate_summarization

def scrape_aljazeera(portal_name ,url,driver):

    try:
        driver.get(url)
    except Exception as e:
        print("Page load failed:", e)
        driver.quit()
        exit()

    driver.implicitly_wait(5)
    news_items = []


    article_cards=driver.find_elements(By.CLASS_NAME,"article-card")


    # print(article_cards)

    print(f"Found {len(article_cards)} li elements")

    # --- Extract title and link ---
    for card in article_cards:
        try:
            link_elem = card.find_element(By.TAG_NAME, "a")
            title = card.find_element(By.CSS_SELECTOR, "h3 span").text.strip()
            link = link_elem.get_attribute("href")
        except:
            title = link = "N/A"

        # Extract description

        try:
            try:
                driver1 = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
                driver1.set_page_load_timeout(20)  # Maximum time to wait for page load
                driver1.get(link)

                # Optional: wait a few seconds for JS content to load if needed
                driver1.implicitly_wait(20)  # Not strictly necessary, but can help

                published_time=driver1.find_element(By.CSS_SELECTOR,".article-info .article-dates .date-simple span").text.strip()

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

