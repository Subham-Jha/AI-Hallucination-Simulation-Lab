import plotly.express as px
import pandas as pd


def create_tfidf_graph(tfidf_data):

    df = pd.DataFrame(tfidf_data)

    fig = px.bar(
        df,
        x="word",
        y="weight",
        title="TF-IDF Word Importance"
    )

    return fig


def create_similarity_graph(sentences, similarities):

    df = pd.DataFrame({
        "Sentence": sentences,
        "Similarity": similarities
    })

    fig = px.bar(
        df,
        x="Sentence",
        y="Similarity",
        title="Cosine Similarity Scores"
    )

    return fig