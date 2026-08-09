from transformers import pipeline
classifier = pipeline("sentiment-analysis")
text = input("Enter a sentence:")
result = classifier(text)[0]
print("\nSentiment:", result["label"])
print("Confidence:", result["score"])