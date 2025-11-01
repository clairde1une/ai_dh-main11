# 大语言模型模块 - 简化版（仅用于语音对话）
import json
import emoji
from openai import OpenAI

# 加载配置
with open('data/db/config.json', 'r', encoding='utf-8') as file:
    config = json.load(file)

mate_name = config["虚拟伙伴名称"]
prompt = config["虚拟伙伴人设"]
username = config["用户名"]

# 加载API密钥
with open('data/set/key_set.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()
sf_key = lines[1].strip()

# API配置
sf_url = "https://api.siliconflow.cn/v1"

# 对话历史
try:
    with open('data/db/memory.db', 'r', encoding='utf-8') as memory_file:
        openai_history = json.load(memory_file)
except:
    openai_history = []


def remove_emoji_using_lib(text):
    """使用emoji库移除表情"""
    return emoji.replace_emoji(text, replace='')


def chat_llm(msg):
    """调用大语言模型 - 简化版，只使用DeepSeek-R1"""
    global openai_history
    
    try:
        # 使用DeepSeek-R1-7B
        client = OpenAI(base_url=sf_url, api_key=sf_key)
        openai_history.append({"role": "user", "content": msg})
        
        messages = [{"role": "system", "content": prompt}]
        messages.extend(openai_history)
        
        completion = client.chat.completions.create(
            model="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B",
            messages=messages
        )
        
        response = completion.choices[0].message.content
        print("response content:::")
        print(response)

        clean_response = remove_emoji_using_lib(response)
        response = clean_response


        openai_history.append({"role": "assistant", "content": response})
        
        # 保存历史
        with open('data/db/memory.db', 'w', encoding='utf-8') as f:
            json.dump(openai_history, f, ensure_ascii=False, indent=4)
        
        # 过滤思维链
        if "</think>" in response:
            response = response.split("</think>")[-1].strip()
        
        return response
        
    except Exception as e:
        return f"对话出错: {str(e)}"


def clear_history():
    """清空对话历史"""
    global openai_history
    openai_history = []
    with open('data/db/memory.db', 'w', encoding='utf-8') as f:
        json.dump([], f)