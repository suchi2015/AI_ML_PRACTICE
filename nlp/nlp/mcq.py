# Source - https://stackoverflow.com/questions/77449429/trying-to-create-multiple-choice-questions-based-on-text
# Posted by Pramit , modified by community. See post 'Timeline' for change history
# Retrieved 3/30/2026, License - null

from transformers import T5ForConditionalGeneration, T5Tokenizer
import nltk
import random

# Load the T5 model and tokenizer
model_name = 't5-base'
model = T5ForConditionalGeneration.from_pretrained(model_name)
tokenizer = T5Tokenizer.from_pretrained(model_name)

while True:
    # Ask the user for input text
    input_text = input("Enter the input text (or 'exit' to quit): ")

    if input_text.lower() == 'exit':
        break

    # Tokenize the input text
    words = nltk.word_tokenize(input_text)

    # Remove stopwords
    stop_words = set(nltk.corpus.stopwords.words('english'))
    filtered_words = [word for word in words if word.lower() not in stop_words]

    # Extract key terms (nouns and proper nouns)
    key_terms = [word for word, pos in nltk.pos_tag(filtered_words) if pos in ['NN', 'NNS', 'NNP', 'NNPS']]

    # Shuffle the key terms
    random.shuffle(key_terms)

    # Generate 5 multiple-choice questions
    questions = []
    for term in key_terms[:5]:  # Limit to 5 key terms
        options = random.sample(key_terms, 4)
        options.append(term)
        random.shuffle(options)
        correct_answer = options.index(term)

        # Identify the part of speech
        pos = nltk.pos_tag([term])[0][1]

        if pos.startswith('N'):
            question = f"What is the noun '{term}'?"
        elif pos.startswith('V'):
            question = f"How important is the verb '{term}'?"
        elif pos.startswith('R'):
            question = f"What is the adverb describing '{term}'?"
        elif pos.startswith('J'):
            question = f"What is the adjective describing '{term}'?"
        else:
            question = f"What is '{term}'?"

        questions.append((question, options, correct_answer))

    # Print the generated questions
    for i, (question, options, correct_answer) in enumerate(questions):
        print(f"Question {i + 1}: {question}")
        for j, option in enumerate(options):
            print(f"   {chr(65 + j)}. {option}")
        print(f"Correct Answer: {chr(65 + correct_answer)}\n")

# Exiting the loop
print("Goodbye!")