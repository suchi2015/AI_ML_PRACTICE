from textblob import TextBlob # type: ignore

# Step 1: Input
text = input("Enter text: ")

# Step 2: Convert to TextBlob
blob = TextBlob(text)

# Step 3: Correct spelling
corrected_text = blob.correct()

# Step 4: Output
print("Original Text:", text)
print("Corrected Text:", corrected_text)