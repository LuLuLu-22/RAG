import subprocess
import requests
from openai import OpenAI
import json

client = OpenAI(api_key = "sk-4e754bc551af44a29fa4a7b13fc7b771",
base_url = "https://api.deepseek.com/v1")

tools = [
    {
        "type":"function",
        "function":{
            "name":"get_weather",
            "description":"查询某城市的天气",
            "paeameters":{
                "type":"object",
                "properties":{
                    "city"{
                        "type":"string",
                        "description":"某城市名称",
                    }
                },
                "required":["city"]
            
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"open_local_app",
            "description":"获取应用名称",
            "parameters":{
                "type":"object",
                "properties":{
                    "app_name":{
                        "type":"string",
                        "enum":[calculator,notepad]
                        "description":"应用名称",
                        }
                },
                "required":["app_name"]
            }
        
        }
        
    }
]

def get_weather(city):
    try:
        url = f'https://devapi.qweather.com/v7/weather/now?location={city}&key=d34d0379275c4c07af6745acc6ecbb9b'
        response = requests.get(url)
        return response.text.strip()
    except Exception as e:
        return f'查询失败：{str(e)}'

def open_local_app(app_name):
    try:
        if app_name == 'calculator':
            subprocess.Popen('calc')
        elif app_name == 'notepad':
            subprocess.Popen('notepad')
        return f'打开{app_name}成功！'
    except Exception as e:
        return f'打开{app_name}失败{str(e)}'

def run_agent():
    messages = [
        {"role":"user","content":"帮我看看上海的天气，顺便帮我打开计算机"}
    ]
    response = client.caht.completions.create(
        model = "deepseek-chat",
        messages = messages,
        tools = tools,
        tool_choice = "auto"
    )

    response_message = response.choices[0].message
    tool_calls = response_message.tool_calls

    if tool_calls:
        print(f'AI决定使用{len(tool_calls)}个工具')
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            function_args = tool_call.function.arguments
        
            if function_name == "get_weather":
                function_response = get_weather(function_args.get('city'))
            elif function_name == "open_local_app":
                function_response = open_local_app(function_args.get('app_name'))
            messages.append({
                "tool_call_id":tool_call.id,
                "role":"tool",
                "name":function_name,
                "content":function_response
            })
            final_response = client.chat.completions.create(
                model = "deepseek-chat",
                messages = messages
            )
            print(final_response.choices[0].message.content)

if __name__ == "__main__":
    run_agent()
    



    