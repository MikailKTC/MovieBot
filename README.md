# MovieBot — Content-Based Movie Recommendation Chatbot

A command-line movie recommendation engine and interactive chatbot built from scratch in Python. MovieBot processes natural-language user prompts, vectorizes movie descriptions using a bag-of-words model, and ranks recommendations via cosine similarity—without relying on external machine learning or NLP libraries.

---

## Features

* **From-Scratch NLP Pipeline (`utils.py`):** Tokenizes raw text, strips trailing punctuation, filters common English stop words while preserving token order, and maps text into count vectors over a shared vocabulary.
* **Cosine Similarity Ranking (`movie.py` & `moviebot.py`):** Computes vector norms and dot products using Python's standard `math` library to score and rank relevant films while preserving original ordering on ties.
* **Fault-Tolerant CSV Ingestion (`data_loader.py`):** Parses movie datasets, gracefully handles missing files, skips malformed records, and reconstructs descriptions containing commas.
* **Interactive CLI (`MovieBot.chat`):** Supports natural-language recommendation queries, case-insensitive title lookups (`info <title>`), and clean session termination (`quit`).

---

## Project Structure

```text
moviebot/
├── utils.py          # Text preprocessing, stop-word filtering, vectorization & cosine similarity
├── movie.py          # Movie class definition, attribute validation & similarity scoring
├── data_loader.py    # CSV parser and dataset validation
├── moviebot.py       # Top-N ranking algorithm and interactive MovieBot class
├── movies.csv        # Sample movie dataset (title, genres, description)
└── README.md         # Project documentation
```

---

## Getting Started

### Prerequisites
* **Python 3.8+** (uses only the Python standard library)

### Running the Chatbot

1. Clone the repository and navigate into the project directory:
   ```bash
   git clone [https://github.com/MikailKTC/moviebot.git](https://github.com/MikailKTC/moviebot.git)
   cd moviebot
   ```

2. Launch an interactive chat session from the terminal:
   ```bash
   python -c "from moviebot import MovieBot; MovieBot('movies.csv').chat()"
   ```

### Example Session

```text
Welcome to MovieBot!
What do you want to watch? A young man and woman fall in love
1. The Notebook
2. Paddington
What do you want to watch? info the notebook
Title: The Notebook
Genres: romance, drama
Description: A poor young man and a rich young woman fall in love during one summer, but her family keeps them apart.
What do you want to watch? kids play a game
1. Jumanji
What do you want to watch? quit
Goodbye!
```

---

## Design & Ethical Considerations

* **Relevance vs. Discovery:** Prioritizing user-aligned preferences maximizes immediate relevance and trust, though pure content-based filtering can create a filter bubble that limits exposure to unfamiliar genres.
* **Algorithmic Transparency:** Providing concise, jargon-free explanations—showing that recommendations are based on keyword overlap with movie genres and descriptions—builds user confidence without cluttering the interface.
* **Age-Appropriate Filtering:** Keyword matching alone cannot enforce content boundaries; production deployment would require an explicit age-rating attribute on each `Movie` object and upfront age verification.
* **Privacy-Preserving Personalization:** Rather than collecting personally identifiable information (PII), tailored watch histories and genre preferences can be stored locally in an anonymous profile with a built-in reset command.

---
## Academic Source & Context

Source: COMP 202 — Foundations of Programming, McGill University (Fall 2026).

## Author

**Mikail Katircio**  
[GitHub](https://github.com/MikailKTC)
