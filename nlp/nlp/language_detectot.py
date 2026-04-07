from langdetect import detect, detect_langs # type: ignore

# Step 1: Take input
text = input("Enter text: ")

# Step 2: Detect language
lang = detect(text)

# Step 3: Get probability (confidence)
lang_probs = detect_langs(text)

# Step 4: Print results
print("Detected Language Code:", lang)
print("Language Probabilities:", lang_probs)

# Optional: Convert code to full name
languages = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "fr": "French",
    "de": "German"
}

print("Detected Language:", languages.get(lang, "Unknown"))