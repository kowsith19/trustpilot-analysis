import pandas as pd
from textblob import TextBlob

# Load data
df = pd.read_csv("trustpilot_reviews.csv")

# Drop empty reviews
df.dropna(subset=["Review"], inplace=True)

# Function to assign sentiment
def get_sentiment(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0.1:
        return "Positive"
    elif analysis.sentiment.polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# Group by company and sentiment
sentiment_by_company = df.groupby(["Company", "Sentiment"]).size().unstack(fill_value=0)

# Print results
print("📊 Sentiment Distribution by Company:\n")
print(sentiment_by_company)

# Optional: Save to CSV
sentiment_by_company.to_csv("sentiment_by_company.csv")

import matplotlib.pyplot as plt

# Plotting
sentiment_by_company.plot(kind="bar", figsize=(10, 6))

plt.title("Sentiment Distribution by Company")
plt.xlabel("Company")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=45)
plt.legend(title="Sentiment")
plt.tight_layout()

# Save and show plot
plt.savefig("sentiment_chart.png")
plt.show()

