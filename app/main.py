from app.pipeline import init_rag_pipeline, ask_rag

def main():
    print("=== RAG 基础 Demo ===")
    print("正在初始化知识库，请稍候...\n")

    chunks = init_rag_pipeline()
    print(f"已完成建库，共生成 {len(chunks)} 个文本块。\n")

    while True:
        query = input("请输入你的问题（输入 exit 退出）：").strip()

        if query.lower() == "exit":
            print("已退出。")
            break

        if not query:
            print("输入不能为空。\n")
            continue

        answer, retrieved_chunks = ask_rag(query)

        print("\n检索到的片段：")
        for idx, chunk in enumerate(retrieved_chunks, start=1):
            print(f"{idx}. 来源：{chunk['source']}")
            print(f"   内容：{chunk['content']}")
            print(f"   距离：{chunk['distance']}\n")

        print("最终回答：")
        print(answer)
        print("\n" + "=" * 50 + "\n")

if __name__ == "__main__":
    main()