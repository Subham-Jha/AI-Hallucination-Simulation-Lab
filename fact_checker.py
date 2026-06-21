def detect_hallucination(hallucinated_answer,
                          correct_answer):

    return hallucinated_answer != correct_answer

# hallucinated = \
# "Python was created by Elon Musk."

# correct = \
# "Python was created by Guido van Rossum."

# print(detect_hallucination(
#     hallucinated,
#     correct
# ))