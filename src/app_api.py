import requests

def get_word_info(word):
    url = f"http://127.0.0.1:8000/words/{word}"
    response = requests.get(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        data = response.json()

        word = data[0]["word"]

        meanings = data[0]['meanings'] 
        first_meaning = meanings[0] #fisrt mean
        final_mean = first_meaning['definitions'][0]['definition'] 
        synonyms = first_meaning.get("synonyms", [])
        antonyms = first_meaning.get("antonyms", [])
        example = first_meaning['definitions'][0].get('example', 'Example not available')

#------------------------------------

        phonetics = data[0].get("phonetics", []) #if not exist -->[]
        audio_url = None
        for item in phonetics:
            if item.get("audio"):
                audio_url = item["audio"]
                break
        if audio_url:
            print("فایل صوتی پیدا شد")
        else:
            print("فایل صوتی موجود نیست")


        phonetic_text = "Not available"
        for item in phonetics:
            if "text" in item:
                phonetic_text = item["text"]
                break
#-------------------------------------------
        
        return word ,final_mean , phonetic_text , audio_url, synonyms, antonyms, example

