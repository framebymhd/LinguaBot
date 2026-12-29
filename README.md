# LinguaBot 🤖📚

A Telegram bot for learning English vocabulary, built with Python, FastAPI, and SQLite.

## Features

- Search for English words and view their definitions.
- Listen to word pronunciations.
- View synonyms, antonyms, and examples.
- Get random English words.
- Take multiple-choice vocabulary quizzes.
- Store words and user information in an SQLite database.

## Technologies Used

- Python
- pyTelegramBotAPI
- FastAPI
- SQLite
- Requests
- REST API

## Development Journey

The project initially used an external dictionary API to retrieve English word information.

Later, it was extended with a custom FastAPI backend and an SQLite database to store and manage vocabulary data locally.

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Configure your Telegram bot token before running the application.

## Run the Application

Start the API:

```bash
uvicorn linguabot_api:app --reload
```

Run the Telegram bot:

```bash
python app.py
```

## Purpose

This project was created as a learning exercise to practice Telegram bot development, REST API integration, database management, and Python programming.