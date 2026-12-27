from sentence_transformers import SentenceTransformer
import numpy as np
model=SentenceTransformer("all-MiniLM-L6-v2")

docs = [
    "select_for_update locks rows until the end of the transaction.",
    "Migrations propagate model changes into your database schema.",
    "Django stores passwords as salted hashes using PBKDF2.",
    "Template tags let you add logic such as loops inside HTML.",
    "An index speeds up lookups on a database column.",
]

doc_vectors=model.encode(docs, normalize_embeddings=True)

def search(question, k=2):
    # TODO 1: embed the question the same way as the docs
    ques_vector=model.encode(question, normalize_embeddings=True)
    # TODO 2: score every doc (dot product of its vector and the question's)
    score=np.dot(doc_vectors,ques_vector)
    # TODO 3: return the k best (score, doc) pairs, highest first
    score_fin=list(zip(score,docs))
    res=sorted(score_fin, reverse=True)
    return res[0:k]

questions=[
    "How do I stop two people editing the same record?",
    "What's the best pizza here?"
]
for q in questions:
    print("\nQ:",q)
    for score,doc in search(q):
        print(round(float(score),3),doc)