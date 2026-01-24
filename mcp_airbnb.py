import asyncio
from google.genai import types
from google.adk.agents.llm_agent import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset, StdioServerParameters
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from dotenv import load_dotenv
load_dotenv()


import os
os.environ['GOOGLE_API_KEY'] = "enter your google api key here"

async def get_tools_async():
    """Gets tools from the AirBNB MCP Server."""
    print("Attempting to connect to MCP AirBNB server...")
    toolset = McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command='npx', 
                args=["-y",   
                      "@openbnb/mcp-server-airbnb",
                      "--ignore-robots-txt",
                    ],
            )
        )
    )
    tools = await toolset.get_tools()
    print("MCP Toolset created successfully.")
    return tools, toolset

async def get_agent_async():
    """Creates an ADK Agent equipped with tools from the MCP Server."""
    tools, exit_stack = await get_tools_async()
    print(f"Fetched {len(tools)} tools from MCP server.")
    root_agent = LlmAgent(
        model='gemini-2.0-flash',
        name='airbnb_assistant',
        instruction='Help user interact with the AirBNB website and listings.',
        tools=tools, 
    )
    return root_agent, exit_stack

async def async_main(query: str):
    session_service = InMemorySessionService()
    session = await session_service.create_session(
       state={}, app_name='airbnb_assistant', user_id='user_fs'
    )
    content = types.Content(role='user', parts=[types.Part(text=query)])
    root_agent, exit_stack = await get_agent_async()
    runner = Runner(
        app_name='airbnb_assistant',
        agent=root_agent,
        session_service=session_service,
    )
    print("Running agent...")
    events_async = runner.run_async(
        session_id=session.id, user_id=session.user_id, new_message=content
    )
    async for event in events_async:
        print(f"Event received: {event.content}")

    print("Closing MCP server connection...")
    await exit_stack.close()
    print("Cleanup complete.")

if __name__ == '__main__':
   input_query = "what are the available AirBNB listings in Vadodara for 2 days from 18th April to 20th April 2025?"
   asyncio.run(async_main(input_query))