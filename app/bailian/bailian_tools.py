from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

llm = ChatOpenAI(
    model="qwen-max-latest",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=SecretStr("sk-2419ac437211472e80e41d3002568051"),
    streaming=True,
)

prompt_template = PromptTemplate.from_template("今天{something}怎么样？")
prompt = prompt_template.format(something="天气")

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一位{role}专家,擅长回答{domain}领域的问题"),
        ("user", "用户问题:{question}"),
    ]
)
# 模板+变量=>提示词
prompt = chat_prompt_template.format_messages(
    role="编程", domain="Web开发", question="如何构建一个基于Vue的前端应用?"
)

resq = llm.stream(prompt)

for chunk in resq:
    print(chunk.content, end="")
