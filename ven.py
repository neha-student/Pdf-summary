from textblob import TextBlob

def analyze_sentiment(text):
    """
    Analyzes a given text and returns its sentiment (Positive, Negative, or Neutral)
    along with the polarity score (-1.0 to 1.0).
    """
    # Create a TextBlob object
    blob = TextBlob(text)
    
    # Get the polarity score (-1 is most negative, 1 is most positive)
    polarity = blob.sentiment.polarity
    
    # Determine sentiment based on polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    return sentiment, polarity

if __name__ == "__main__":
    # Test sentences
    sentences = [
        "I absolutely love this beautiful day!",
        "This is the worst experience ever, I hate it.",
        "The car is parked outside.",
        "I am so happy and excited!",
        "I feel terrible and very sad today."
    ]
    
    print("--- Sentiment Analysis Test ---")
    for sentence in sentences:
        sentiment, score = analyze_sentiment(sentence)
        print(f"\nSentence: '{sentence}'")
        print(f"Sentiment: {sentiment}")
        print(f"Score: {score:.2f}")
