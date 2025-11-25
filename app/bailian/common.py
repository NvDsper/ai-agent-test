from langchain_openai import ChatOpenAI
from pydantic import SecretStr
from langchain_core.prompts import (
    ChatPromptTemplate,
    ChatMessagePromptTemplate,
    FewShotPromptTemplate,
    PromptTemplate,
)

llm = ChatOpenAI(
    model="qwen-max-latest",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=SecretStr("sk-2419ac437211472e80e41d3002568051"),
    streaming=True,
)

system_message_template = ChatMessagePromptTemplate.from_template(
    template="你是一位{role}专家,擅长回答{domain}领域的问题",
    role="system",
)
human_message_template = ChatMessagePromptTemplate.from_template(
    template="用户问题:{question}",
    role="user",
)
chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        system_message_template,
        human_message_template,
    ]
)

example_template = "输入:{input}\n输出:{output}"
examples = [
    {"input": "将'Hello'翻译成中文", "output": "你好"},
    {"input": "将'Goodbye'翻译成中文", "output": "再见"},
]
few_shot_prompt_template = FewShotPromptTemplate(
    examples=examples,
    example_prompt=PromptTemplate.from_template(example_template),
    prefix="请将以下英文翻译成中文:",
    suffix="输入:{text}\n输出:",
    input_variables=["text"],
)
