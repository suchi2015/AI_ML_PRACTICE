# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .ai_engine import generate_sql, run_sql


# @api_view(['POST'])
# def ask_chatbot(request):
#     print("chatbot api called")

#     question = request.data.get("question")
#     user_id = request.user.id

#     sql = generate_sql(question, user_id)

#     result = run_sql(sql)

#     return Response({
#         "sql": sql,
#         "result": result
#     })

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .ai_engine import generate_sql, run_sql


# @api_view(["POST"])
# def ask_chatbot(request):

#     question = request.data.get("question")
#     print("user query -->",question)

#     # temporary test user id
#     user_id = 1

#     sql = generate_sql(question, user_id)

#     result = run_sql(sql)

#     return Response({
#         "sql": sql,
#         "result": result
#     })

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .ai_engine import generate_sql,generate_sql_llama, run_sql, format_response


@api_view(["POST"])
def ask_chatbot(request):

    try:
        question = request.data.get("question")

        if not question:
            return Response({"error": "Question is required"}, status=400)

        print("User Query -->", question)

        # Temporary test user id
        user_id = 1

        # Generate SQL
        sql = generate_sql(question, user_id)

        # Run SQL
        result = run_sql(sql)

        # Convert result to natural language
        answer = format_response(question, result)

        return Response({
            "question": question,
            "sql": sql,
            "data": result,
            "answer": answer
        })

    except Exception as e:

        print("Chatbot Error:", str(e))

        return Response({
            "error": str(e)
        }, status=500)
        
        
        
        
@api_view(["POST"])
def ask_Llama_chatbot(request):

    try:
        question = request.data.get("question")

        if not question:
            return Response({"error": "Question is required"}, status=400)

        print("User Query -->", question)

        # Temporary test user id
        user_id = 1

        # Generate SQL
        sql = generate_sql_llama(question, user_id)

        # Run SQL
        result = run_sql(sql)

        # Convert result to natural language
        answer = format_response(question, result)

        return Response({
            "question": question,
            "sql": sql,
            "data": result,
            "answer": answer
        })

    except Exception as e:

        print("Chatbot Error:", str(e))

        return Response({
            "error": str(e)
        }, status=500)