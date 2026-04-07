from sklearn.feature_extraction.text import TfidfVectorizer # type: ignore
from sklearn.metrics.pairwise import cosine_similarity # type: ignore

# Step 1: Input sentences
text1 = input("Enter first sentence: ")
text2 = input("Enter second sentence: ")

# Step 2: Convert to TF-IDF vectors
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform([text1, text2])

# Step 3: Calculate similarity
similarity = cosine_similarity(vectors[0], vectors[1])

# Step 4: Print result
score = similarity[0][0]
print("Similarity Score:", score)

# Step 5: Interpretation
if score > 0.7:
    print("Highly Similar")
elif score > 0.4:
    print("Moderately Similar")
else:
    print("Not Similar")