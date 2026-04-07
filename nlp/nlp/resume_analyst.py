import nltk # type: ignore
from nltk.tokenize import word_tokenize # type: ignore
from sklearn.feature_extraction.text import TfidfVectorizer # type: ignore
from sklearn.metrics.pairwise import cosine_similarity # type: ignore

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

# for skill in skills_list:
#     if skill in text:
#         found_skills.append(skill)
found_skills = []

for skill in skills_list:
    if " " in skill:
        if skill in text:
            found_skills.append(skill)
    else:
        if skill in words:
            found_skills.append(skill)

# Step 5: Remove duplicates
found_skills = list(set(found_skills))

# Step 6: Print result
print("Skills found:")
print(found_skills)


#________________resume analysis_________

# text1="".join(found_skills)
# text2="".join(skills_list)

# vectorizer=TfidfVectorizer()
# vectors=vectorizer.fit_transform([text1,text2])
# similarity =cosine_similarity(vectors[0], vectors[1])
# score= similarity[0][0]
# print ( "your resume similarity score is ", score )

# if score > 0.7:
#     print("You are selected for this job")
# elif score > 0.4 :
#     print( " you need to imporve your skill set yet to select for this ")
# else:
#     print("sorry you are rejected ")

# ____________ resume analysis (FIXED) ____________

user_skills = set(found_skills)
required_skills = set(skills_list)

# Find matching skills
matched_skills = user_skills.intersection(required_skills)

# Calculate score
score = len(matched_skills) / len(required_skills)

print("Matched skills:", matched_skills)
print("Your resume score:", score)

# Decision
if score > 0.5:
    print("You are selected for this job")
elif score > 0.2:
    print("You need to improve your skill set")
else:
    print("Sorry, you are rejected")
