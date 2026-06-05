from django.shortcuts import render
from textblob import TextBlob

def home(request):
    result = ""

    if request.method == "POST":
        sentence = request.POST.get("sentence", "")

        analysis = TextBlob(sentence)
        polarity = analysis.sentiment.polarity

        if polarity > 0:
            result = "Positive"
        elif polarity < 0:
            result = "Negative"
        else:
            result = "Neutral"

    return render(request, "analyze.html", {"result": result})