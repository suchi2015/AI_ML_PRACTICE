import nltk # type: ignore
from nltk.tokenize import word_tokenize # type: ignore

# Download once
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Step 1: Sample resume text
text = input("Enter resume text: ").lower()

# Step 2: Tokenize
words = word_tokenize(text)

# Step 3: Predefined skills list
skills_list = [
    "python", "java", "c", "c++", "sql",
    "react", "node", "javascript", "html", "css",
    "machine learning", "data science"
]

# Step 4: Extract skills
found_skills = []

for skill in skills_list:
    if skill in text:
        found_skills.append(skill)

# Step 5: Remove duplicates
found_skills = list(set(found_skills))

# Step 6: Print result
print("Skills found:")
print(found_skills)