# # # from transformers import pipeline

# # # print("textGen file is called , please wait ")
# # # generator= pipeline("my dfream is",model='gpt2')
# # # response=generator("ai responsed  like this",max_size=30, num_return_sequence=2)
# # # print (response[0]['generated text '])


# # from transformers import pipeline

# # # Load text generation pipeline
# # generator = pipeline("text-generation", model="gpt2")

# # # Give input (prompt)
# # response = generator("my dfream is to become", max_new_tokens=50, num_return_sequences=2)

# # # Print output
# # for res in response:
# #     print(res['generated_text'])
    
    
    
# from transformers import pipeline

# # Load model
# generator = pipeline("text-generation", model="gpt2")

# print("Chatbot started! Type 'exit' to stop.\n")

# while True:
#     user_input = input("You: ")

#     if user_input.lower() == "exit":
#         print("Chatbot ended.")
#         break

#     response = generator(
#         user_input,
#         max_new_tokens=50,
#         do_sample=True,
#         temperature=0.7
#     )

#     print("Bot:", response[0]['generated_text'])

from transformers import pipeline # type: ignore

# Better model
chatbot = pipeline("text2text-generation", model="google/flan-t5-small")

print("Chatbot started! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chatbot(user_input, max_new_tokens=50)

    print("AI:", response[0]['generated_text'])