from transformers import pipeline

classifier = pipeline("text-classification")

text = "I absolutely love this phone!"

result = classifier(text)

print(result)