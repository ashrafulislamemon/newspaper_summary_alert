import json

def extract_ids_safe(result_json: str):
    """
    Extract Similar and Unique IDs safely from grouped JSON.
    If Similar is missing or empty, returns empty list.
    """
    data = json.loads(result_json)

    # Safe Similar extraction
    similar_ids = []
    for group in data.get('Similar', []):
        items = group.get('items', [])
        if items:  # only if items exist
            similar_ids.append([item['id'] for item in items])

    # Safe Unique extraction
    unique_ids = [item['id'] for item in data.get('Unique', []) if 'id' in item]

    return {
        "SimilarIDs": similar_ids,
        "UniqueIDs": unique_ids[:4]
    }

