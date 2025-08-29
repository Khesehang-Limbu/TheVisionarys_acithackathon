from decouple import config
import requests

def search_google(query, num_results=5):
    url = config("GOOGLE_SEARCH_ENDPOINT")
    params = {
        "key": config("GOOGLE_SEARCH_API"),
        "cx": config("GOOGLE_SEARCH_ENGINE_ID"),
        "q": query,
        "num": num_results,
    }

    response = requests.get(url, params=params)
    data = response.json()

    results = []
    if "items" in data:
        for item in data["items"]:
            results.append({
                "title": item.get("title"),
                "link": item.get("link"),
                "snippet": item.get("snippet"),
            })
    return results

def search_youtube(query, num_results=5):
    url = config("YOUTUBE_SEARCH_ENDPOINT")
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": num_results,
        "key": config("GOOGLE_SEARCH_API"),
    }
    response = requests.get(url, params=params)
    data = response.json()

    results = []
    if "items" in data:
        for item in data["items"]:
            video_id = item["id"]["videoId"]
            snippet = item["snippet"]
            results.append({
                "title": snippet["title"],
                "description": snippet["description"],
                "thumbnail": snippet["thumbnails"]["default"]["url"],
                "url": f"https://www.youtube.com/watch?v={video_id}",
            })
    return results