import mysql.connector
import json
from typing import List, Dict, Any


db_config: Dict[str, str] = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "newschannel",
}


def fetch_first_zero_status_news_json() -> str:
    """
    Fetches the first scrape_id's news where status=0 
    and returns the result as a JSON string.
    """

    conn = None
    cursor = None
    data_list: List[Dict[str, Any]] = []

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        sql_query = """
        SELECT
            L.id,
            L.newspaper_name,
            L.title,
            L.link,
            L.published_time,
            L.scrape_id
        FROM
            latest_news AS L
        WHERE
            L.scrape_id = (
                SELECT scrape_id 
                FROM final_table 
                WHERE status = 0
                ORDER BY scrape_id ASC  
                LIMIT 1
            );
        """

        cursor.execute(sql_query)
        column_names = [i[0] for i in cursor.description]
        results = cursor.fetchall()

        for row in results:
            data_list.append(dict(zip(column_names, row)))

    except mysql.connector.Error as err:
        print(f"Error fetching data: {err}")
        return "[]"

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()

    return json.dumps(data_list, ensure_ascii=False, indent=4)



def update_query_status(scrape_id: int, status: int) -> None:
    """
    Updates the status of a given scrape_id in the final_table.
    """

    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        update_query = """
        UPDATE final_table
        SET status = %s
        WHERE scrape_id = %s;
        """

        cursor.execute(update_query, (status, scrape_id))
        conn.commit()

    except mysql.connector.Error as err:
        print(f"Error updating status: {err}")

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


import mysql.connector
import json
from typing import List, Dict, Any

# ---------------- Database Config ----------------
db_config: Dict[str, str] = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "newschannel",
}

import mysql.connector
import json
from typing import Dict, Any, List

db_config: Dict[str, str] = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "newschannel",
}
import mysql.connector
import json
from typing import Dict, Any, List

# ---------------- Database Config ----------------
db_config: Dict[str, str] = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "newschannel",
}
import mysql.connector
import json
from typing import Dict, Any, List

# ---------------- Database Config ----------------
db_config: Dict[str, str] = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "newschannel",
}

def fetch_news(ids_json: dict) -> dict:
    """
    Fetch news from latest_news table:
    - First item in each Similar group → full details
    - Rest of Similar items → only id, newspaper_name, link
    - UniqueIDs → full details
    """
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    result: Dict[str, List[Any]] = {"SimilarGroups": [], "Unique": []}

    # ---------------- Similar Groups ----------------
    for group in ids_json.get("SimilarIDs", []):
        grp_list = []
        for idx, nid in enumerate(group):
            if idx == 0:
                cursor.execute("""
                    SELECT id, newspaper_name, title, link, summarized_description, published_time
                    FROM latest_news
                    WHERE id = %s
                """, (nid,))
                row = cursor.fetchone()
                if row:
                    grp_list.append({
                        "id": row[0],
                        "newspaper_name": row[1],
                        "title": row[2],
                        "link": row[3],
                        "summarized_description": row[4],
                        "published_time": str(row[5])
                    })
            else:
                cursor.execute("""
                    SELECT id, newspaper_name, link
                    FROM latest_news
                    WHERE id = %s
                """, (nid,))
                row = cursor.fetchone()
                if row:
                    grp_list.append({
                        "id": row[0],
                        "newspaper_name": row[1],
                        "link": row[2]
                    })
        result["SimilarGroups"].append(grp_list)

    # ---------------- Unique News ----------------
    for nid in ids_json.get("UniqueIDs", []):
        cursor.execute("""
            SELECT id, newspaper_name, title, link, summarized_description, published_time
            FROM latest_news
            WHERE id = %s
        """, (nid,))
        row = cursor.fetchone()
        if row:
            result["Unique"].append({
                "id": row[0],
                "newspaper_name": row[1],
                "title": row[2],
                "link": row[3],
                "summarized_description": row[4],
                "published_time": str(row[5])
            })

    cursor.close()
    conn.close()
    return result

# def print_news_output(data):
    

#     for group_index, group in enumerate(data["SimilarGroups"], start=1):
       
#         for idx, news in enumerate(group):

#             # FIRST NEWS → Full details
#             if idx == 0:
#                 print("🚨  NEWS  SOURCE🚨 –", news["newspaper_name"])
#                 print("📌 Title:", news["title"])
#                 print("🕒 Published:", news["published_time"])
#                 print("🔗 Read more:", news["link"])
#                 print("📝 Summary:", news["summarized_description"])
               

#             # Other Items → Only link + newspaper
#             else:
#                 print(f"➡️ More Source ({news['newspaper_name']}): {news['link']}")
#         print("-" * 60)

   

#     for news in data["Unique"]:
#         print("🚨  NEWS  SOURCE 🚨 –", news["newspaper_name"])
#         print("📌 Title:", news["title"])
#         print("🕒 Published:", news["published_time"])
#         print("🔗 Read more:", news["link"])
#         print("📝 Summary:", news["summarized_description"])
#         print("-" * 60)


def generate_news_text(data):
    similar_lines = []
    unique_lines = []

    # ----------- Similar Groups (ALL TOGETHER) -----------
    for group in data["SimilarGroups"]:
        for idx, news in enumerate(group):

            if idx == 0:  # Full details
                similar_lines.append(f"🚨  NEWS  SOURCE🚨 – {news['newspaper_name']}")
                similar_lines.append(f"📌 Title: {news['title']}")
                similar_lines.append(f"🕒 Published: {news['published_time']}")
                similar_lines.append(f"🔗 Read more: {news['link']}")
                similar_lines.append(f"📝 Summary: {news['summarized_description']}")
                similar_lines.append("==========")

            else:
                similar_lines.append(
                    f"➡️ More Source ({news['newspaper_name']}): {news['link']}"
                )

        similar_lines.append("-" * 60)

    # Final similar output text
    similar_text = "\n".join(similar_lines)

    # ----------- Unique News (ALL TOGETHER) -----------
    for news in data["Unique"]:
        unique_lines.append(f"🚨  NEWS  SOURCE 🚨 – {news['newspaper_name']}")
        unique_lines.append(f"📌 Title: {news['title']}")
        unique_lines.append(f"🕒 Published: {news['published_time']}")
        unique_lines.append(f"🔗 Read more: {news['link']}")
        unique_lines.append(f"📝 Summary: {news['summarized_description']}")
        unique_lines.append("-" * 60)

    # Final unique output text
    unique_text = "\n".join(unique_lines)

    return similar_text, unique_text



import json

def update_news_ids(scrape_id: str, news_dict: dict) -> None:
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        update_query = """
        UPDATE final_table
        SET news_ids = %s
        WHERE scrape_id = %s;
        """

        json_value = json.dumps(news_dict, ensure_ascii=False)

        cursor.execute(update_query, (json_value, scrape_id))
        conn.commit()

    except mysql.connector.Error as err:
        print(f"Error updating news_ids: {err}")

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
# ---------------- Example Usage ----------------
if __name__ == "__main__":
    pass
    # ids_json = {
    #     "SimilarIDs": [[274, 290, 291, 339], [281, 293, 298], [284, 316]],
    #     "UniqueIDs": [273, 275, 276]
    # }
    # data = fetch_news(ids_json)
    # print(json.dumps(data, indent=4, ensure_ascii=False))

    # data = fetch_news(ids_json)
    # print_news_output(data)
