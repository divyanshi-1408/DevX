import re
import math
import hashlib

VECTOR_SIZE = 256


class EmbeddingVector(list):
    def tolist(self):
        return list(self)


def generate_embedding(text):
    vector = [0.0] * VECTOR_SIZE

    words = re.findall(r"\b\w+\b", str(text).lower())

    for word in words:
        digest = hashlib.md5(
            word.encode("utf-8")
        ).hexdigest()

        index = int(digest, 16) % VECTOR_SIZE
        vector[index] += 1.0

    magnitude = math.sqrt(sum(x * x for x in vector))

    if magnitude:
        vector = [x / magnitude for x in vector]

    return EmbeddingVector(vector)