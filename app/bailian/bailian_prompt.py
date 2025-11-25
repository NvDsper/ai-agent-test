from common import few_shot_prompt_template


# system_message_template = ChatMessagePromptTemplate.from_template(
#     template="你是一位{role}专家,擅长回答{domain}领域的问题",
#     role="system",
# )
# human_message_template = ChatMessagePromptTemplate.from_template(
#     template="用户问题:{question}",
#     role="user",
# )
# chat_prompt_template = ChatPromptTemplate.from_messages(
#     [
#         system_message_template,
#         human_message_template,
#     ]
# )
# # 模板+变量=>提示词
# prompt = chat_prompt_template.format_messages(
#     role="编程", domain="Web开发", question="如何构建一个基于Vue的前端应用?"
# )

prompt = few_shot_prompt_template.format(text="Thank you")
print(prompt)
# resQ = llm.stream(prompt)

# for chunk in resQ:
#     print(chunk.content, end="")
