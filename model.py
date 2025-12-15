from preprocess import clean_text

fake_keywords = [
    "shocking", "miracle", "breaking", "secret", "exposed",
    "banned", "cancer cure", "illegal", "government hiding",
    "you won't believe", "conspiracy"
]

real_keywords = [
    "report", "announced", "official", "research", "confirmed",
    "study", "data", "verified", "statement", "evidence"
]

def predict_news(text):
    text = clean_text(text)

    fake_score = sum(word in text for word in fake_keywords)
    real_score = sum(word in text for word in real_keywords)

    if fake_score > real_score:
        return "Fake News ❌", fake_score, real_score
    elif real_score > fake_score:
        return "Real News ✔", fake_score, real_score
    else:
        return "Uncertain ⚠️", fake_score, real_score
