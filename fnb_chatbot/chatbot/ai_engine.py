# # from langchain_community.llms import Ollama
# # from django.db import connection


# # # llm = Ollama(model="llama3")
# # llm = Ollama(model="deepseek-coder:latest")



# # # def generate_sql(question, user_id):

# #     # schema = """
# #     # Tables:

# #     # users(user_id,name,phone)

# #     # plans(plan_id,plan_name,price,data_limit_gb,validity_days)

# #     # subscriptions(subscription_id,user_id,plan_id,status,start_date,end_date,is_deleted)

# #     # payments(payment_id,user_id,amount,status)

# #     # campaigns(campaign_id,campaign_name)

# #     # campaign_conditions(condition_id,campaign_id,plan_id)

# #     # """

# # #     prompt = f"""
# # #     You are a PostgreSQL expert.

# # #     Database schema:
# # #     {schema}

# # #     Logged in user_id = {user_id}

# # #     User question:
# # #     {question}

# # #     Generate SQL query only.
# # #     """

# # #     sql = llm.invoke(prompt)

# # #     return sql



# # # def generate_sql(question, user_id):

# # #     schema = """
# # #     Tables:

# # #     users(user_id,name,phone)

# # #     plans(plan_id,plan_name,price,data_limit_gb,validity_days)

# # #     subscriptions(subscription_id,user_id,plan_id,status,start_date,end_date,is_deleted)

# # #     payments(payment_id,user_id,amount,status)

# # #     campaigns(campaign_id,campaign_name)

# # #     campaign_conditions(condition_id,campaign_id,plan_id)
# # #     """

# # #     prompt = f"""
# # #     You are a PostgreSQL expert.

# # #     Database schema:
# # #     {schema}

# # #     The logged in user id is {user_id}.

# # #     Rules:
# # #     - Always use user_id = {user_id}
# # #     - Do NOT use placeholders
# # #     - Return ONLY SQL query

# # #     Question:
# # #     {question}
# # #     """

# # #     sql = llm.invoke(prompt)

# # #     return clean_sql(sql, user_id)


# # def generate_sql(question, user_id):

# #     schema = """
# #     Tables:

# #     users(user_id,name,phone)

# #     plans(plan_id,plan_name,price,data_limit_gb,validity_days)

# #     subscriptions(subscription_id,user_id,plan_id,status,start_date,end_date,is_deleted)

# #     payments(payment_id,user_id,amount,status)

# #     campaigns(campaign_id,campaign_name)

# #     campaign_conditions(condition_id,campaign_id,plan_id)
# #     """

# #     prompt = f"""
# # You are a PostgreSQL expert.

# # Database schema:

# # users(user_id,name,phone)

# # plans(plan_id,plan_name,price,data_limit_gb,validity_days)

# # subscriptions(subscription_id,user_id,plan_id,status,start_date,end_date,is_deleted)

# # payments(payment_id,user_id,amount,status)

# # campaigns(campaign_id,campaign_name)

# # campaign_conditions(condition_id,campaign_id,plan_id)

# # IMPORTANT RULES:
# # - Use ONLY the column names listed above.
# # - Never invent column names.
# # - plans.plan_id joins with subscriptions.plan_id
# # - subscriptions.user_id refers to the logged in user.

# # Logged in user id = {user_id}

# # Return ONLY SQL query.

# # User Question:
# # {question}
# # """
# #     sql = llm.invoke(prompt)

# #     return clean_sql(sql, user_id)

   

# # # def run_sql(sql):

# # #     with connection.cursor() as cursor:
# # #         cursor.execute(sql)
# # #         result = cursor.fetchall()

# # #     return result


# # def run_sql(sql):

# #     if not sql.lower().startswith("select"):
# #         raise Exception("Only SELECT queries are allowed")

# #     with connection.cursor() as cursor:
# #         cursor.execute(sql)
# #         result = cursor.fetchall()

# #     return result

    
# # def clean_sql(sql, user_id):

# #     sql = sql.replace("```sql", "")
# #     sql = sql.replace("```", "")

# #     sql = sql.replace("[logged in user_id]", str(user_id))
# #     sql = sql.replace("current_user_id", str(user_id))

# #     return sql.strip()

# from langchain_community.llms import Ollama
# from django.db import connection
# import re


# # Load local LLM
# llm = Ollama(model="deepseek-coder:latest")


# # ----------------------------------
# # Generate SQL from user question
# # ----------------------------------
# def generate_sql(question, user_id):

#     schema = """
#     Tables:

#     users(user_id,name,phone)

#     plans(plan_id,plan_name,price,data_limit_gb,validity_days)

#     subscriptions(subscription_id,user_id,plan_id,status,start_date,end_date,is_deleted)

#     payments(payment_id,user_id,amount,status)

#     campaigns(campaign_id,campaign_name)

#     campaign_conditions(condition_id,campaign_id,plan_id)
#     """

#     prompt = f"""
# You are an AI assistant that converts natural language questions into PostgreSQL queries.

# Database Tables:

# users
# plans
# subscriptions
# campaigns
# campaign_conditions
# campaign_history

# Table Relationships:

# subscriptions.user_id → users.user_id
# subscriptions.plan_id → plans.plan_id
# campaign_conditions.campaign_id → campaigns.campaign_id

# Important Rules:

# 1. Active plans are stored in the subscriptions table.
# 2. subscriptions.status values are: 'active', 'expired', 'cancelled'.
# 3. campaigns table stores all marketing campaigns.
# 4. campaign_conditions defines which plans/users qualify for campaigns.

# Campaign Conditions:

# condition_type values:
# - plan_type
# - user_type
# - plan_id
# - min_price
# - region

# Operators:
# = , >= , <= , IN

# Important Logic:

# If the user asks about offers or campaigns:
# → Query campaigns table.

# If the user asks about offers for their active plan:
# → Join subscriptions + plans + campaigns + campaign_conditions.

# Always filter campaigns using:
# NOW() BETWEEN start_date AND end_date
# AND campaigns.status = 'active'

# Example 1:
# User: What offers are available?
# SQL:
# SELECT campaign_name, discount_type, discount_value
# FROM campaigns
# WHERE status='active'
# AND NOW() BETWEEN start_date AND end_date;

# Example 2:
# User: Are there offers for my active plan?
# SQL:
# SELECT c.campaign_name, c.discount_type, c.discount_value
# FROM campaigns c
# JOIN campaign_conditions cc ON c.campaign_id = cc.campaign_id
# JOIN subscriptions s ON s.user_id = 1
# WHERE LOWER(s.status)='active';

# Return only SQL query.
# Do not explain anything.
# """
#     sql = llm.invoke(prompt)

#     print("\n==============================")
#     print("AI RAW OUTPUT:")
#     print(sql)

#     cleaned_sql = clean_sql(sql, user_id)

#     print("\nAI CLEAN SQL:")
#     print(cleaned_sql)
#     print("==============================\n")

#     return cleaned_sql


# # ----------------------------------
# # Clean AI SQL output
# # ----------------------------------
# # def clean_sql(sql, user_id):

# #     if not sql:
# #         raise Exception("AI did not return SQL")

# #     # remove markdown
# #     sql = sql.replace("```sql", "")
# #     sql = sql.replace("```", "")

# #     # replace placeholders
# #     sql = sql.replace("[logged in user_id]", str(user_id))
# #     sql = sql.replace("current_user_id", str(user_id))
# #     sql = sql.replace("None", str(user_id))

# #     # extract SQL query
# #     match = re.search(r"(SELECT .*?;)", sql, re.IGNORECASE | re.DOTALL)

# #     if match:
# #         sql = match.group(1)

# #     sql = sql.strip()

# #     return sql


# import re

# def clean_sql(sql):
#     sql = re.sub(r"```sql", "", sql)
#     sql = re.sub(r"```", "", sql)
#     sql = sql.strip()

#     # remove explanation lines
#     lines = sql.split("\n")
#     sql_lines = []

#     for line in lines:
#         if line.strip().lower().startswith(("select", "with", "insert", "update", "delete")):
#             sql_lines.append(line)
#         elif sql_lines:
#             sql_lines.append(line)

#     return "\n".join(sql_lines)


# # ----------------------------------
# # Validate SQL safety
# # ----------------------------------
# def validate_sql(sql):

#     sql_lower = sql.lower().strip()

#     # allow only safe queries
#     allowed = ["select", "with"]

#     if not any(sql_lower.startswith(a) for a in allowed):
#         raise Exception(f"Unsafe SQL generated: {sql}")

#     # block dangerous keywords
#     blocked = ["drop", "delete", "update", "insert", "alter"]

#     for word in blocked:
#         if word in sql_lower:
#             raise Exception(f"Blocked dangerous SQL keyword: {word}")

#     return True


# # ----------------------------------
# # Execute SQL safely
# # ----------------------------------
# def run_sql(sql):

#     validate_sql(sql)

#     with connection.cursor() as cursor:

#         cursor.execute(sql)

#         columns = [col[0] for col in cursor.description]

#         rows = cursor.fetchall()

#     # convert rows → dictionaries
#     result = []

#     for row in rows:
#         row_dict = {}
#         for i, col in enumerate(columns):
#             row_dict[col] = row[i]
#         result.append(row_dict)

#     return result










from langchain_community.llms import Ollama
from django.db import connection
import re
import os

from langchain_google_genai import ChatGoogleGenerativeAI
#_______________________________________
llama_llm=Ollama(model='llama3',temperature=0)
deepllm=Ollama(model='deepseek-coder')
#______________________________________

 # ghoogle gemeni api key 
#______________________________________
# os.environ["GOOGLE_API_KEY"] = "AIzaSyDO9Zp-J_hDgokCY9WGecmrJM9qovOuH3I"
# os.environ["GOOGLE_API_KEY"] = "AIzaSyCtvxdriKwX2uiSwRYrV0HbapCrC_Ty3VA"
os.environ["GOOGLE_API_KEY"] = "AIzaSyD9C18a7DZIFpgqwXrnLobG9HFCuuAnQp0"



llm = ChatGoogleGenerativeAI(
    # model="gemini-2.0-flash",
    model="gemini-3-flash-preview",
    
    
    # model = genai.GenerativeModel('gemini-1.5-flash')
    temperature=0
)

# --------------------------------
# Load LLM
# --------------------------------

# llm = Ollama(model="deepseek-coder:latest")
#_______________________________________
def generate_sql_llama(question,user_id):
    prompt=f"""
    You are a PostgreSQL expert.

Convert the user question into ONE SQL query.

STRICT RULES:
1. Use ONLY the columns listed in the schema.
2. NEVER invent column names.
3. Return ONLY SQL.
4. Do NOT explain anything.

Important Logic Rules:

1. If the user asks about **offers, discounts, promotions**
   → query from campaigns table.

2. Offers must be:
   campaigns.status='active'
   AND NOW() BETWEEN start_date AND end_date

3. If the user asks about **my active plan**
   → join subscriptions and plans.

4. Active plan condition:
   subscriptions.status='active'

5. If the user asks:
   "offers on my plan"
   → join campaigns + campaign_conditions + subscriptions + plans

6. NEVER use columns that do not exist.

User id = {user_id}

Database Schema:

users(user_id, name, phone)

plans(
plan_id,
plan_name,
plan_type,
price,
data_limit_gb,
call_minutes,
sms_limit,
validity_days
)

subscriptions(
subscription_id,
user_id,
plan_id,
status,
start_date,
end_date,
is_deleted
)

campaigns(
campaign_id,
campaign_name,
description,
discount_type,
discount_value,
start_date,
end_date,
status
)

campaign_conditions(
condition_id,
campaign_id,
condition_type,
operator,
value
)

campaign_history(
history_id,
campaign_id,
user_id,
subscription_id,
discount_applied
)

Important Rules:

Active plans:
subscriptions.status='active'

Active campaigns:
campaigns.status='active'

Valid campaign time:
NOW() BETWEEN start_date AND end_date

User id = {user_id}

Question:
{question}
    
    
    """
    
    response=llama_llm.invoke(prompt)
    print ("\n LLAMA RAW OUTPUT \n", response)
    sql= clean_sql(response)
    print("\n clean sql \n ", sql)
    
    return sql


def format_response(question, result):
    if not result:
        return " No matching data found."
    prompt = f""" 
User Question:
{question}

Database Result:
{result} 

write a short helpful answer for the user.
Do not mention SQL.
    """
    
    answer = llama_llm.invoke(prompt)
    
    return answer

#__________ 
def ask_database_llama(question, user_id):
    sql = generate_sql(question, user_id)
    result = run_sql(sql)
    answer = format_response(question, result)
    
    return {
         "sql":sql,
         "data":result,
         "answer":answer
     }

# --------------------------------
# Generate SQL
# --------------------------------
def generate_sql(question, user_id):

    prompt = f"""
You are a PostgreSQL expert.

Convert the user question into ONE SQL query.

STRICT RULES:
1. Use ONLY the columns listed in the schema.
2. NEVER invent column names.
3. Return ONLY SQL.
4. Do NOT explain anything.

Important Logic Rules:

1. If the user asks about **offers, discounts, promotions**
   → query from campaigns table.

2. Offers must be:
   campaigns.status='active'
   AND NOW() BETWEEN start_date AND end_date

3. If the user asks about **my active plan**
   → join subscriptions and plans.

4. Active plan condition:
   subscriptions.status='active'

5. If the user asks:
   "offers on my plan"
   → join campaigns + campaign_conditions + subscriptions + plans

6. NEVER use columns that do not exist.

User id = {user_id}

Database Schema:

users(user_id, name, phone)

plans(
plan_id,
plan_name,
plan_type,
price,
data_limit_gb,
call_minutes,
sms_limit,
validity_days
)

subscriptions(
subscription_id,
user_id,
plan_id,
status,
start_date,
end_date,
is_deleted
)

campaigns(
campaign_id,
campaign_name,
description,
discount_type,
discount_value,
start_date,
end_date,
status
)

campaign_conditions(
condition_id,
campaign_id,
condition_type,
operator,
value
)

campaign_history(
history_id,
campaign_id,
user_id,
subscription_id,
discount_applied
)

Important Rules:

Active plans:
subscriptions.status='active'

Active campaigns:
campaigns.status='active'

Valid campaign time:
NOW() BETWEEN start_date AND end_date

User id = {user_id}

User Question:
{question}
"""

    response = llm.invoke(prompt).content
    
    # Fix Gemini response format
    if isinstance(response, list):
        response = response[0]["text"]

    # print("\nAI RAW OUTPUT:\n", response)

    # sql = clean_sql(response)

    print("\nAI RAW OUTPUT:\n", response)

    sql = clean_sql(response)

    print("\nCLEAN SQL:\n", sql)

    return sql


# --------------------------------
# Clean SQL
# --------------------------------
# def clean_sql(text):

#     if not text:
#         raise Exception("AI returned empty response")

#     text = text.replace("```sql", "")
#     text = text.replace("```", "")

#     match = re.search(r"(SELECT[\s\S]*?);", text, re.IGNORECASE)

#     if match:
#         return match.group(1)

#     match = re.search(r"(SELECT[\s\S]*)", text, re.IGNORECASE)

#     if match:
#         return match.group(1)

#     raise Exception("No SQL found")

def clean_sql(text):

    if not text:
        raise Exception("AI returned empty response")

    if isinstance(text, list):
        text = text[0]["text"]

    text = text.replace("```sql", "")
    text = text.replace("```", "")

    match = re.search(r"(SELECT[\s\S]*?);", text, re.IGNORECASE)

    if match:
        return match.group(1)

    match = re.search(r"(SELECT[\s\S]*)", text, re.IGNORECASE)

    if match:
        return match.group(1)

    raise Exception("No SQL found")


# --------------------------------
# Validate SQL safety
# --------------------------------
def validate_sql(sql):

    sql_lower = sql.lower().strip()

    if not sql_lower.startswith(("select", "with")):
        raise Exception("Only SELECT queries allowed")

    blocked = [
        "drop",
        "delete",
        "update",
        "insert",
        "alter",
        "truncate"
    ]

    for word in blocked:
        if word in sql_lower:
            raise Exception(f"Blocked SQL keyword: {word}")

    return True


# --------------------------------
# Execute SQL
# --------------------------------
def run_sql(sql):

    validate_sql(sql)

    with connection.cursor() as cursor:

        cursor.execute(sql)

        columns = [col[0] for col in cursor.description]

        rows = cursor.fetchall()

    result = []

    for row in rows:

        row_dict = {}

        for i, col in enumerate(columns):
            row_dict[col] = row[i]

        result.append(row_dict)

    return result


# --------------------------------
# Convert DB result to answer
# --------------------------------
def format_response(question, result):

    if not result:
        return "No matching data found."

    prompt = f"""
User Question:
{question}

Database Result:
{result}

Write a short helpful answer for the user.
Do not mention SQL.
"""

    answer = llm.invoke(prompt).content

    return answer


# --------------------------------
# Complete AI pipeline
# --------------------------------
def ask_database(question, user_id):

    sql = generate_sql(question, user_id)

    result = run_sql(sql)

    answer = format_response(question, result)

    return {
        "sql": sql,
        "data": result,
        "answer": answer
    }