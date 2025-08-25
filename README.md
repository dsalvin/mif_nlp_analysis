# Africa Governance News Sentiment Analysis Dashboard

## Introduction

This project is a data analysis pipeline that fetches news articles related to governance and policy in several African nations, performs sentiment analysis on the content, and generates a visual report. 

---

## Features

- **Live Data Ingestion**: Fetches recent news articles from the NewsAPI's comprehensive `/everything` endpoint.
- **NLP Sentiment Analysis**: Applies the VADER sentiment analysis model to score each article's content as positive, neutral, or negative.
- **Statistical Reporting**: Generates a text-based summary in the console, showing overall sentiment distribution and top news sources.
- **Visual Dashboard**: Creates and displays a multi-plot dashboard using Matplotlib and Seaborn, visualizing the sentiment distribution and breakdown by top sources.
- **Data Export**: Saves the final, enriched data with sentiment scores to a CSV file for further analysis.

---

## Technologies Used

- **Language**: Python
- **Data Manipulation**: Pandas
- **Machine Learning/NLP**: NLTK, VADER
- **Data Visualization**: Matplotlib, Seaborn
- **API Interaction**: Requests

---

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/mif_nlp_analysis.git](https://github.com/dsalvin/mif_nlp_analysis.git)
    cd mif_nlp_analysis
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

---

## Usage

1.  **Add your API Key**: Open the `get_news_data.py` file and add your NewsAPI key to the `API_KEY` variable.

2.  **Fetch Live Data**: Run the data fetching script. This will create the `news_articles.json` file.
    ```bash
    python get_news_data.py
    ```

3.  **Run the Analysis**: Run the main analysis and reporting script. This will print a report, show the visualization, and save the final CSV.
    ```bash
    python create_report.py
    ```

---

## Sample Output

![Sentiment Analysis Dashboard](screenshot.png)

