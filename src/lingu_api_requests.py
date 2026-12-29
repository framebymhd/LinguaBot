
import requests

def get_word_info(word):
    url = f"http://127.0.0.1:8000/words/{word}"
    response = requests.get(url)

    if response.status_code != 200:
        return "ERROR"

    data = response.json()

    if "message" in data:
        return "ERROR"

    return (
        data["word"],
        data["meaning"],
        data["phonetic"],
        data["audio_url"],
        data["synonyms"],
        data["antonyms"],
        data["example"],
        data["persian_meaning"]
    )

def get_all_words():
    url = "http://127.0.0.1:8000/getallwords"
    response = requests.get(url)

    if response.status_code != 200:
        return []

    return response.json()
