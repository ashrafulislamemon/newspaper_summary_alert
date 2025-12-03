import json
import logging
import numpy as np
import ollama
from  db_reader import update_query_status, fetch_first_zero_status_news_json, update_news_ids ,fetch_news,generate_news_text# Import the DB function
from output_maker import extract_ids_safe
import os
from sendwhatsapp_func import send_whatsapp
# Setup logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# Embedding Generation Using Ollama
def get_ollama_embeddings(text_list: list, model_name: str):
    embeddings = []
    for text in text_list:
        response = ollama.embeddings(model=model_name, prompt=text)
        embeddings.append(response["embedding"])
    return np.array(embeddings, dtype="float32")


def main():

    # Fetch news data directly from DB
    logger.info("📰 Fetching news data from database...")
    news_json_str = fetch_first_zero_status_news_json()  # This returns JSON string
    news_data = json.loads(news_json_str)  # Convert JSON string to Python list of dicts

    if not news_data:
        logger.info("⚠️ No news data found. Exiting.")
        return

    titles = [item["title"] for item in news_data]
    logger.info(f"✔ Loaded {len(news_data)} titles")

    # Load model and compute embeddings
    logger.info("🔤 Generating embeddings using Ollama model...")
    embeddings = get_ollama_embeddings(titles, model_name="embeddinggemma:300m")
    logger.info("✔ Generated embeddings")

    # Compute Cosine Similarity from embedding
    logger.info("🔍 Computing similarities...")
    norm_embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
    similarities = np.dot(norm_embeddings, norm_embeddings.T)

    # Grouping Logic
    grouped = []
    used = set()

    for i in range(len(news_data)):
        if i in used:
            continue
        group = [news_data[i]]
        used.add(i)

        for j in range(i + 1, len(news_data)):
            if j not in used and similarities[i][j] > 0.65:
                group.append(news_data[j])
                used.add(j)

        grouped.append(group)

    # Pairing Similar & Unique Titles
    result = {
        "Similar": [
            {"items": [{"id": item["id"], "title": item["title"]} for item in group]}
            for group in grouped
            if len(group) > 1
        ],
        "Unique": [
            {"id": group[0]["id"], "title": group[0]["title"]}
            for group in grouped
            if len(group) == 1
        ],
    }

    # Save results into JSON
    logger.info("💾 Saving results...")
    with open("grouped_news.json", "w", encoding="utf8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    logger.info("✅ Completed successfully!")


    update_query_status(scrape_id=news_data[0]["scrape_id"], status=1)

    result_json = open("grouped_news.json", "r", encoding="utf8").read()
    id_data = extract_ids_safe(result_json)
    print(id_data)

    update_news_ids(news_data[0]["scrape_id"], id_data)

    data = fetch_news(id_data)

    # print(json.dumps(data, indent=4, ensure_ascii=False))

    # print_news_output(data)

    print("-" * 60)

    similar,unique=generate_news_text(data)

    send_whatsapp(similar)
    send_whatsapp(unique)
   

    file_path = "grouped_news.json"

    if os.path.exists(file_path):
        os.remove(file_path)


if __name__ == "__main__":
    main()







