import spacy

# Load model once
nlp = spacy.load("en_core_web_sm")


def extract_entities(text):

    doc = nlp(text)

    entities = []

    for ent in doc.ents:
        entities.append({
            "text": ent.text,
            "label": ent.label_
        })

    return entities

# paragraph = """
# I am from Australia and was born in 2004.
# """

# print(extract_entities(paragraph))