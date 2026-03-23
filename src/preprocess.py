import pandas as pd
import os
import re

def clean_text(text):
    # lowercase
    text = text.lower()
    
    # remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # remove special characters
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    
    # remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def main():
    # load raw data
    df = pd.read_csv("data/raw/IMDB Dataset.csv")

    # apply cleaning
    df["review"] = df["review"].apply(clean_text)

    # convert sentiment to numeric
    df["sentiment"] = df["sentiment"].map({"positive": 1, "negative": 0})

    # create processed folder if not exists
    os.makedirs("data/processed", exist_ok=True)

    # save processed data
    df.to_csv("data/processed/processed.csv", index=False)

    print("Preprocessing completed and data saved to data/processed/processed.csv")

if __name__ == "__main__":
    main()