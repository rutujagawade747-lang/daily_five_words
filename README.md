# Daily 5 Words 📚

## 📌 Project Overview
Daily 5 Words is a Python-based vocabulary learning project that helps users improve their English vocabulary by learning five new words every day.

The application generates simple and intermediate English words, provides their meanings and example sentences, and encourages users to use each word in their own sentences.

## ✨ Features
- Generates 5 new English vocabulary words daily (3 simple and 2 intermediate).
- Provides word meanings, parts of speech, and example sentences using OpenAI API.
- Asks users to create their own sentences using the given words.
- Checks whether the target word is present in the user's sentence.
- Stores learned words and sentences in a JSON file.
- Keeps track of previously learned words to avoid repetition.

## 🛠️ Technologies Used
- Python
- OpenAI API (GPT-4o-mini)
- JSON
- Python-dotenv

## ⚙️ How It Works
1. Generates five new vocabulary words.
2. Displays the meaning and example of each word.
3. Asks the user to write a sentence using each word.
4. Checks whether the target word is present in the sentence.
5. Saves the learned words and sentences in a JSON file.
6. Displays previously learned words.

## 📂 Project Structure
```text
Daily_5_Words/
│
├── main.py
├── daily_words.json
├── .env
├── .gitignore
└── README.md
```

## 🚀 How to Run the Project

1. Clone this repository.
2. Install the required dependencies:
   ```bash
   pip install openai python-dotenv
   ```
3. Create a `.env` file and add your OpenAI API key:
   ```env
   OPENAI_KEY=your_api_key_here
   ```
4. Run the application:
   ```bash
   python main
