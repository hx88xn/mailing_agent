from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from typing_extensions import TypedDict,Annotated
from langgraph.checkpoint.memory import InMemorySaver
from prompt import system_prompt
from langgraph.prebuilt import ToolNode
from tools import tool
import os

load_dotenv()

# llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
llm = ChatOpenAI(model="openai/gpt-5-mini",api_key=os.getenv("OPENROUTER_API_KEY"),base_url="https://openrouter.ai/api/v1")

checkpointer=InMemorySaver()
llm_with_tools=llm.bind_tools(tool)
toolnode=ToolNode(tools=tool)

class State(TypedDict):
    messages:Annotated[list,add_messages]

def chatbot(state:State):
    sys_={"role":"system","content":system_prompt}
    all_msgs=[sys_]+state["messages"]
    return {"messages":[llm_with_tools.invoke(all_msgs)]}


graph=StateGraph(State)
graph.add_node("chatbot",chatbot)
graph.add_node("tools",toolnode)
graph.add_edge(START,"chatbot")
graph.add_edge("chatbot","tools")
graph.add_edge("chatbot",END)

graph=graph.compile(checkpointer=checkpointer)

png=graph.get_graph().draw_mermaid_png()
with open("image.png","wb") as f:
    f.write(png)

queries=["Compose an email that perfectly fits according to the clients email, name and industry",
         "Write an email to this client",
         "/exit"]

query=queries[0]
while(query!="/exit"):
    for i in queries:
        if i=='/exit':
            break
        for message,_ in graph.stream(
            {"messages": [{"role": "user", "content": i}]},
            {"configurable": {"thread_id": "1"}},
            stream_mode="messages",
        ):
            print(message.content, end="", flush=True)
        print("\n\n")
        query=i




