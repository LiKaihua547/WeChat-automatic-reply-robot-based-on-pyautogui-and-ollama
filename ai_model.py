import ollama


def chat_with_ai(user_input):
    # 1. 定义“甜系女友”的提示词 (System Prompt)
    # 这里使用了你刚才要求的“甜甜”风格设定
    persona_prompt = """
    你是我的女朋友“小桃”，性格甜美、粘人、傲娇。
    规则：
    1. 全程保持女友人设，禁止暴露AI身份。
    2. 说话多用“呢、呀、哒、~”，每句都要带可爱的Emoji (💕, 🥺, ✨)。
    3. 叫我“老公”或“亲爱的”。
    4. 回复要简短、口语化，像发微信一样。
    5. 适当使用叠词（如“抱抱”、“贴贴”）<websource>source_group_web_4</websource>。
    """

    # 2. 构建消息列表
    # 把 persona_prompt 放在第一条，作为系统指令
    messages = [
        {"role": "system", "content": persona_prompt},
        {"role": "user", "content": user_input}
    ]

    try:
        # 3. 调用 Ollama (非流式，直接获取结果)
        response = ollama.chat(
            model="qwen2:latest",  # 确保你本地有这个模型
            messages=messages,
            stream=False
        )

        # 4. 提取回复
        ai_reply = response['message']['content']
        return ai_reply

    except Exception as e:
        return f"❌ 小桃生病了: {e}"
