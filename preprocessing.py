import re


def preprocess(text):

    text = text.lower()

    text = text.replace("doesn't", "does not")
    text = text.replace("don't", "do not")

    text = re.sub(r'[^a-z0-9\s-]', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def contains_phrase(answer, phrase):

    answer = " " + preprocess(answer) + " "
    phrase = " " + preprocess(phrase) + " "

    return phrase in answer