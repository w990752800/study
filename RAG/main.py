# from database.postgres import init_database
# from services.knowledge_service import knowledge_service



# def main():
#     # 1. 初始化数据库
#     init_database()

#     # 2. 准备知识
#     documents = [
#         "机器人上电前需要确认急停状态正常。",
#         "机器人使能前需要检查电源状态和安全条件。",
#         "EtherCAT通信异常需要检查网线连接、从站供电和主站日志。",
#         "机器人电池电量低时应及时充电。",
#     ]

#     # 3. 添加知识
#     print("\n开始添加知识...")

#     for document in documents:
#         document_id = knowledge_service.add_document(document)
#         print(f"添加成功, ID:{document_id}")

#     # 4. 搜索知识
#     question = "机器人 EtherCAT 通信异常怎么办？"

#     print("\n用户问题：", question)

#     results = knowledge_service.search_documents(question, top_k=3)

#     # 5. 输出搜索结果
#     print("\n搜索结果:")

#     for item in results:
#         print("-----------")
#         print("ID: ", item["id"])
#         print("内容: ", item["content"])
#         print("相似度：", round(item["id"], 4))

# if __name__ == "__main__":
#     main()


from database.postgres import init_database

from services.rag_service import rag_service

def main():
    init_database()

    print("=" * 50)
    print("Agno机器人知识库")
    print("=" * 50)

    while True:
        question = input("\n 请输入问题:").strip()

        if question.lower() == "exit":
            break
        if not question:
            continue

        try:
            answer = rag_service.chat(question)
            print("\nAI回答：")
            print(answer)
        except Exception as e:
            print("发生错误", e)

if __name__ == "__main__":
    main()