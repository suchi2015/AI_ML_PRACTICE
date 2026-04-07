# import pandas as pd
# import re
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.naive_bayes import MultinomialNB
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score




# # Step 1: Load Data
# df = pd.read_csv("data.csv")

# # Step 2: Clean Text
# def clean_text(text):
#     text = text.lower()
#     text = re.sub(r'[^a-z\s]', '', text)
#     return text

# df['message'] = df['message'].apply(clean_text)

# # Step 3: Convert Text to Numbers

# vectorizer = TfidfVectorizer()
# X = vectorizer.fit_transform(df['message'])
# y = df['label']

# # Step 4: Train Model

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# model = MultinomialNB()
# model.fit(X_train, y_train)

# # Step 5: Test Model

# y_pred = model.predict(X_test)
# print("Accuracy:", accuracy_score(y_test, y_pred))

# # Step 6: Custom Input
# def predict_spam(text):
#     text = clean_text(text)
#     vec = vectorizer.transform([text])
#     return model.predict(vec)[0]

# # Try your own input
# print(predict_spam("hello good morning, you won lucky latery  "))


from assistant.voice import listen
from assistant.speak import speak
from assistant.brain import get_response
from assistant.commands import handle_commands

while True:
    user_input = listen()

    if not user_input:
        continue

    print("You:", user_input)

    # Check custom commands
    command = handle_commands(user_input)

    if command:
        speak(command)
        continue

    # AI response
    reply = get_response(user_input)
    speak(reply)