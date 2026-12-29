import sqlite3

DB_NAME = 'linguabot.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()

def create_users_table():
    query = '''
    CREATE TABLE IF NOT EXISTS users
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER UNIQUE,
        username TEXT,
        first_name TEXT,
        join_date TEXT
    )
    '''

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

#############################################################
def create_words_table():
    query = '''
    CREATE TABLE IF NOT EXISTS words
    (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        word TEXT UNIQUE,
        meaning TEXT,
        phonetic TEXT,
        example TEXT,
        synonyms TEXT,
        antonyms TEXT,
        audio_url TEXT,
        persian_meaning TEXT
    )
    '''

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()
####################################################

####################################################

def add_user(telegram_id, username, first_name):

    query = '''
    INSERT OR IGNORE INTO users
    (telegram_id, username, first_name, join_date)
    VALUES (?, ?, ?, datetime('now'))
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(query, (telegram_id, username, first_name))

    conn.commit()
    conn.close()

#========================== ok for both api ===========================
def add_word(word, meaning, phonetic, example, synonyms, antonyms, audio_url, persian_meaning):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = '''
    INSERT OR IGNORE INTO words
    (word, meaning, phonetic, example, synonyms, antonyms, audio_url, persian_meaning)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    '''

    cursor.execute(query, (word, meaning, phonetic, example, str(synonyms), str(antonyms), audio_url, persian_meaning))

    conn.commit()
    conn.close()


#*****************************ارتباط با api ******************************
def get_word(word):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = "SELECT * FROM words WHERE word = ?"

    cursor.execute(query, (word,))

    result = cursor.fetchone()

    conn.close()

    return result

#************
def get_all_words():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = "SELECT * FROM words"

    cursor.execute(query)

    results = cursor.fetchall()

    conn.close()

    return results


