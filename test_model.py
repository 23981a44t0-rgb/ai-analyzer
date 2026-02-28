from transformers import pipeline

sentiment = pipeline("sentiment-analysis")

result = sentiment("I love this product!")
print(result)