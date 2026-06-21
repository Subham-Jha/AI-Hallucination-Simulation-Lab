from entity_extractor import extract_entities
import random
import re

person_pool=[
    "Alan Turing",
    "Grace Hopper",
    "Donald Knuth",
    "Tim Berners-Lee",
    "Bill Gates",
    "Elon Musk"
]

org_pool = [
    "Google",
    "Microsoft",
    "OpenAI",
    "IBM"
]

location_pool = [
    "India",
    "Germany",
    "Japan",
    "Canada"
]

def inject_hallucination(text):
    hallucinated_text=text
    entities=extract_entities(text)
    
    for entity in entities:
        if entity["label"] == "PERSON":
            new_person = random.choice(person_pool)

            hallucinated_text = hallucinated_text.replace(
                entity["text"],
                new_person
            )

        elif entity["label"] == "DATE":
            match = re.search(r'\d{4}', entity["text"])
            if match:
                old_year=int(match.group())
                new_year=str(old_year+random.randint(1, 10))

                hallucinated_text = hallucinated_text.replace(
                    entity["text"],
                    new_year
                )

        elif entity["label"] == "ORG":
            new_org = random.choice(org_pool)

            hallucinated_text = hallucinated_text.replace(
                entity["text"],
                new_org
            )

        elif entity["label"] == "GPE":
            new_loc = random.choice(location_pool)

            hallucinated_text = hallucinated_text.replace(
                entity["text"],
                new_loc
            )

    return hallucinated_text

# text = "Rahul is from Australia and was born in 2004."
# result = inject_hallucination(text)

# print(result)
