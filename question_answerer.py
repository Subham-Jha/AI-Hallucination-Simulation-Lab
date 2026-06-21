from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def answer_question(paragraph, question):

    # Split paragraph into sentences
    sentences = [s.strip() for s in paragraph.split(".") if s.strip()]

    # Combine question + sentences
    all_text = [question] + sentences

    # TF-IDF
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_text)

    # Question vector
    question_vector = vectors[0]

    # Sentence vectors
    sentence_vectors = vectors[1:]

    # Cosine similarity
    similarities = cosine_similarity(
        question_vector,
        sentence_vectors
    )[0]

    # Best sentence
    best_index = similarities.argmax()

    best_sentence = sentences[best_index]

    # Vocabulary
    feature_names = vectorizer.get_feature_names_out()

    question_weights = vectors[0].toarray()[0]

    tfidf_data = []

    for word, weight in zip(feature_names, question_weights):

        if weight > 0:

            tfidf_data.append({
                "word": word,
                "weight": weight
            })

    return {
        "answer": best_sentence,
        "sentences": sentences,
        "similarities": similarities,
        "tfidf": tfidf_data,
        "best_index": best_index
    }