
# Task 3: spaCy NER + Sentiment (Rule-based)

import spacy

nlp = spacy.load("en_core_web_sm")

reviews = [
    "I bought the Acme Soundbar and the sound quality is amazing. The Acme brand is reliable.",
    "Terrible battery life on this SuperPhone X. Screen cracked after 2 weeks.",
    "Great canvas shoes by UrbanFeet — comfortable and stylish.",
    "The UltraBlend blender is overpriced and stopped working after one month.",
    "Love the picture quality of the PrimeView TV!"
]

positive_words = {"amazing", "great", "good", "love", "comfortable", "reliable"}
negative_words = {"terrible", "overpriced", "stopped", "cracked", "bad", "poor"}

for review in reviews:
    doc = nlp(review)
    ents = [(ent.text, ent.label_) for ent in doc.ents]

    tokens = [t.text.lower() for t in doc]
    pos = sum(1 for t in tokens if t in positive_words)
    neg = sum(1 for t in tokens if t in negative_words)

    sentiment = "positive" if pos > neg else "negative" if neg > pos else "neutral"

    print("Review:", review)
    print("Named Entities:", ents)
    print(f"Sentiment: {sentiment} (+{pos}/-{neg})")
    print("-" * 60)
