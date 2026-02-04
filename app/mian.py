import json #导入json，模块方便转换格式
import requests #导入request方便请求网络
from openai import OpenAI #从OpenAI导入python的库，这是链接 GPT的桥梁
import subprocess #这个操作可以让python向你的电脑发送指令打开你的app

client = OpenAI(api_key = "sk-4e754bc551af44a29fa4a7b13fc7b771",#与OpenAI对话的唯一窗口，会自动寻找api_key与url
base_url = "https://api.deepseek.com/v1")

tools = [                                                       #定义工具
    {
        "type": "function",                                     #跟AI说这是个函数
        "function": {                                           #函数内容
            "name": "get_weather",                              #函数名
            "description": "查询指定城市天气",                    #函数功能介绍
            "parameters": {                                      #函数参数
                "type": "object",                               #参数类型
                "properties": {                                 #参数内容
                    "city": {                                   #参数名
                        "type": "string",                       #参数类型
                        "description": "城市名称"                #参数功能介绍
                    }
                },
                "required": ["city"]                            #必须要填的
            }
        }
    },
    {
        "type": "function",                                     #跟AI说这是个函数
        "function": {                                           #函数内容
            "name": "open_local_app",                           #函数名
            "description": "打开本地应用",                       #函数功能介绍
            "parameters": {                                      #函数参数
                "type": "object",                               #参数类型
                "properties": {                                 #参数内容
                    "app_name": {                               #参数名
                        "type": "string",                       #参数类型
                        "enum": ["calculator","notepad"],       #参数值
                        "description": "应用名称"                #参数功能介绍
                    }
                },      
                "required": ["app_name"]                        #必须要填的
            }
        }
    }
]

def get_weather(city):                                          #定义天气函数
    try:
        print(f"正在联网查询{city}天气")
        url = f"https://devapi.qweather.com/v7/weather/now?location={city}&key=d34d0379275c4c07af6745acc6ecbb9b"#和风天气密钥url
        response = requests.get(url)                            #向和风天气请求网络
        return response.text.trip()                             #返回天气
    except Exception as e:                                      #如果失败
        return f'查询失败:{str(e)}'                              #返回失败原因

def open_local_app(app_name):                                   #定义app函数
    try:
        print(f'正在打开{app_name}')                           
        if app_name == 'calculator':                            #判断参数值
            subprocess.Popen('calc')                            #打开计算器
        elif app_name == 'notepad':                             #判断参数值
            subprocess.Popen('notepad')                         #打开记事本
        return f'打开{app_name}成功'                             #返回成功  
    except Exception as e:                                      #如果失败   
        return  f'打开{app_name}失败:{str(e)}'                  #返回失败原因


def run_agent():                                                #定义主函数                  
    messages = [                                                #定义对话
        {"role":"user","content":"帮我看看上海的天气，顺便帮我打开计算机"}#代表这是用户说的话          
    ]
    print("正在处理请求....")
    response = client.chat.completions.create(                  #让AI自己决定要不要调用工具
        model = "deepseek-chat",
        messages = messages,
        tools = tools,
        tool_choice = "auto"
    )

    response_message = response.choices[0].message              #获取AI核心回复内容
    tool_calls = response_message.tool_calls                    #检查AI是否调用了工具

    if tool_calls:                                              #如果AI调用了工具
        print("AI决定调用{len(tool_calls)}个工具")
        for tool_call in tool_calls:                            #遍历工具箱
            function_name = tool_call.function.name             #提取函数名
            function_args = json.loads(tool_call.function.arguments)#提取函数参数，AI返回的是json字符串，我们需要用json.loads转换成python格式

            if function_name == "get_weather":                  #判断函数名
                function_response = get_weather(function_args.get("city"))#真正运行python代码，拿到结果funtion_response
            elif function_name == "open_local_app":             #判断函数名
                function_response = open_local_app(function_args.get("app_name"))
            messages.append({                                   #把运行结果包装，存入messages
                "tool_call_id": tool_call.id,                   #告诉AI这条结果对应哪一次应用
                "role": "tool",                                 #告诉AI这是工具说的话
                "function": {                                   
                    "name": function_name,                      #告诉AI这是哪个函数返回的结果
                    "content": function_response                #函数返回的结果
                }
            })

        final_response = client.chat.completions.create(        #请求AI根据这些事实结果组织成一句人话回复给客户
            model = "deepseek-chat",                            #使用deepseek模型
            messages = messages
        )
        print(final_response.choices[0].message.content)
        
if __name__ == "__main__":                                     #
    run_agent()

