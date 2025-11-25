from langchain_ollama.chat_models import ChatOllama

if __name__ == "__main__":
    llm = ChatOllama(model="qwen3:0.6b")
    # req = llm.invoke("你是谁？")
    # print(req)

    streamReq = llm.stream("你是谁？")
    for chunk in streamReq:
        print(chunk.content, end="")