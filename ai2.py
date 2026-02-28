from textblob import TextBlob
text = input("Masukkan kalimat: ")
sentiment = TextBlob(text).sentiment.polarity
if sentiment > 0:
    print("AI: Kalimat ini bernada positif 😊")
elif sentiment < 0:
    print("AI: Kalimat ini bernada negatif 😠")
else:
    print("AI: Kalimat ini netral 😐")