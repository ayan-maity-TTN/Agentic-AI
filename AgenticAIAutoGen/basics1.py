# import asyncio
# import os

# from autogen_agentchat.agents import AssistantAgent
# from autogen_agentchat.ui import Console
# from autogen_ext.models.openai import OpenAIChatCompletionClient

# os.environ[
#     "OPENAI_API_KEY"] = "AIzaSyCCfYX4QFPlb90ULCUXTeaTfsfbmsLB_NY"


# async def main1():
#     print( "I am inside function" )

#     model_client = OpenAIChatCompletionClient(
#         model="gemini-1.5-flash-8b" )
#     assistant = AssistantAgent( name="assistant", model_client=model_client )
#     await Console( assistant.run_stream( task="What is 25 * 8?" ) )
#     await model_client.close()


# asyncio.run( main1() )


import asyncio
from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main1():
    print( "I am inside function" )

    model_client = OpenAIChatCompletionClient(
        model="gemini-2.5-flash",
        # api_key="",
    )

    response = await model_client.create([UserMessage(content="What is 25 * 8?", source="user")])
    print(response)
    await model_client.close()


asyncio.run( main1() )


