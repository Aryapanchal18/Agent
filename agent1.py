from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import requests

api_key =""

@tool
def get_weather(city: str) -> str : 
    """This is tool for returning current weather of a city"""
    print("Tool Called")
    response_cordi = requests.get(f'https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1')
    data = response_cordi.json()
    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]
    response_weather = requests.get(f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&timezone=Asia/Kolkata&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code')
    data_weather = response_weather.json()
    return f'Current weather of {city} is {data_weather["current"]["temperature_2m"]}'

llm = ChatOpenAI(
    model = "gpt-4o",
    api_key = api_key
)

llm_with_tools = llm.bind_tools([get_weather])
prompt = input("Enter prompt: ")

response = llm_with_tools.invoke(prompt)
tool_map = {
    "get_weather": get_weather
}

message = []
message.append(prompt)
message.append(response)

if response.tool_calls:
    print(response.tool_calls)
    for  tool_call in response.tool_calls:
        tool_name = tool_call['name']
        tool_args = tool_call['args']
        tool_output = tool_map[tool_name].invoke(tool_args)
        message.append({
            "role":"tool",
            "tool_call_id":tool_call["id"],
            "content":tool_output
        })
        final_msg = llm_with_tools.invoke(message)
        print(final_msg.content)
else:
    print(response.content)


# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langchain_core.messages import HumanMessage, ToolMessage

# api_key = ""


# # API key from environment variable
# api_key = api_key

# if not api_key:
#     raise ValueError("API key not found. Set OPENAI_API_KEY first.")

# # Create weather tool
# @tool
# def get_weather(city: str) -> str:
#     """Get the current weather of a given city."""
#     return f"Current weather of {city} is 28°C"

# # Initialize LLM
# llm = ChatOpenAI(
#     model="gpt-4o",
#     api_key=api_key,
#     temperature=0
# )

# # Bind tools with LLM
# tools = [get_weather]
# llm_with_tools = llm.bind_tools(tools)

# # Tool mapping
# tool_map = {
#     "get_weather": get_weather
# }

# # Take user input
# prompt = input("Enter your prompt: ")

# # Send prompt to LLM
# messages = [HumanMessage(content=prompt)]

# response = llm_with_tools.invoke(messages)

# # Check tool calls
# if response.tool_calls:

#     print("\nTool Calling...")

#     messages.append(response)

#     # Execute requested tools
#     for tool_call in response.tool_calls:

#         tool_name = tool_call["name"]
#         tool_args = tool_call["args"]

#         print("Tool Name:", tool_name)
#         print("Tool Arguments:", tool_args)

#         tool_output = tool_map[tool_name].invoke(tool_args)

#         print("Tool Output:", tool_output)

#         # Add tool result to messages
#         messages.append(
#             ToolMessage(
#                 content=tool_output,
#                 tool_call_id=tool_call["id"]
#             )
#         )

#     # Get final answer from LLM
#     final_response = llm_with_tools.invoke(messages)

#     print("\nFinal Answer:")
#     print(final_response.content)

# else:
#     print("\nFinal Answer:")
#     print(response.content)


