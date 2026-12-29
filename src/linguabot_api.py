from fastapi_offline import FastAPIOffline
import database

app = FastAPIOffline()


@app.get('/')
def get_home():
    return {"message": "Welcome to LinguaBot API"}


@app.get("/words/{word}")
def search_word(word: str):

    result = database.get_word(word)

    if result is None:
        return {"message": "Word not found"}

    return {
        "word": result[1],
        "meaning": result[2],
        "phonetic": result[3],
        "example": result[4],
        "synonyms": result[5],
        "antonyms": result[6],
        "audio_url": result[7],
        "persian_meaning": result[8]
    }


@app.get("/getallwords")
def get_all_words():

    results = database.get_all_words()

    words = []

    for result in results:
        words.append({
            "word": result[1],
            "meaning": result[2],
            "phonetic": result[3],
            "example": result[4],
            "synonyms": result[5],
            "antonyms": result[6],
            "audio_url": result[7],
            "persian_meaning": result[8]
        })

    return words

@app.post('/add-item')
def add_word(
    word: str,
    meaning: str,
    phonetic: str,
    example: str,
    synonyms: str,
    antonyms: str,
    audio_url: str,
    persian_meaning: str):

    result = database.get_word(word)
    if result is not None:
        return {"message": "Word already exists"}

    database.add_word(
        word, meaning, phonetic,example, synonyms, antonyms, audio_url, persian_meaning
    )