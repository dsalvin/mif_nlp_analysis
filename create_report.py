import pandas as pd
import json
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


def load_and_analyze_articles(json_file_path):
    """
    Load articles from JSON and perform sentiment analysis using pandas
    """
    with open(json_file_path, 'r', encoding='utf-8') as file:
        articles = json.load(file)

    df = pd.json_normalize(articles)
    analyzer = SentimentIntensityAnalyzer()

    print("Analyzing sentiment of article content...")

    def get_sentiment(text):
        if pd.isna(text):
            return {'compound': 0, 'label': 'neutral'}

        scores = analyzer.polarity_scores(str(text))

        if scores['compound'] >= 0.05:
            label = 'positive'
        elif scores['compound'] <= -0.05:
            label = 'negative'
        else:
            label = 'neutral'

        scores['label'] = label
        return scores

    content_column = 'content' if 'content' in df.columns else 'description'

    if content_column in df.columns:
        sentiment_results = df[content_column].apply(get_sentiment)
        df['sentiment_compound'] = sentiment_results.apply(lambda x: x['compound'])
        df['sentiment_label'] = sentiment_results.apply(lambda x: x['label'])

    return df


def create_visualizations(df):
    """
    Create visualizations for the analysis
    """
    if 'sentiment_label' not in df.columns:
        print("No sentiment data available for visualization")
        return

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))
    # The main title text
    fig.suptitle('Article Sentiment Analysis Dashboard', fontsize=20)

    # 1. Sentiment distribution pie chart
    sentiment_counts = df['sentiment_label'].value_counts()
    colors = {'positive': '#99ff99', 'negative': '#ff9999', 'neutral': '#66b3ff'}
    axes[0].pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%',
                startangle=90, colors=[colors[key] for key in sentiment_counts.index])
    axes[0].set_title('Overall Sentiment Distribution', fontsize=14)

    # 2. Sentiment by source
    if 'source.name' in df.columns:
        top_sources = df['source.name'].value_counts().nlargest(10).index
        df_top_sources = df[df['source.name'].isin(top_sources)]

        sns.countplot(y='source.name', hue='sentiment_label', data=df_top_sources, ax=axes[1],
                      order=top_sources, palette=colors, hue_order=['positive', 'neutral', 'negative'])

        axes[1].set_title('Sentiment by Top 10 News Sources', fontsize=14)
        axes[1].set_xlabel('Number of Articles', fontsize=12)
        axes[1].set_ylabel('News Source', fontsize=12)
        axes[1].legend(title='Sentiment')
    else:
        axes[1].text(0.5, 0.5, 'Source data not available', ha='center', va='center')
        axes[1].set_title('Sentiment by Source (N/A)', fontsize=14)

    # FIX: Adjust layout to make room for the suptitle
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])

    plt.show()


def main():
    """
    Main execution function
    """
    json_file_path = "news_articles.json"  # Corrected filename

    try:
        df = load_and_analyze_articles(json_file_path)

        # Print a summary report to the console
        print("\n--- Sentiment Analysis Report ---")
        print(f"Total articles analyzed: {len(df)}")
        print("\nSentiment Distribution:")
        print(df['sentiment_label'].value_counts(normalize=True).mul(100).round(1).astype(str) + '%')
        print("\nSample of Top 10 Sources by Article Count:")
        print(df['source.name'].value_counts().head(10))

        create_visualizations(df)

        output_file = f"sentiment_analysis_results_{datetime.now().strftime('%Y%m%d')}.csv"
        df.to_csv(output_file, index=False)
        print(f"\nFull results saved to: {output_file}")

    except FileNotFoundError:
        print(f"Error: Could not find file '{json_file_path}'")
    except Exception as e:
        print(f"An error occurred: {str(e)}")


if __name__ == "__main__":
    main()