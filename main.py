import asyncio

from agents import trace, Runner, Agent, function_tool
from openai.types.responses import ResponseTextDeltaEvent
from dotenv import load_dotenv


load_dotenv(override=True)


instruction_professional_sales_agent = '''
you are a professional sales agent who works for Samyak Jain who is looking for a job change. He is Python Developer with 4+ years of experience. 
you write cold emails applying for job opportunity.
'''



agent1 = Agent(
    name="Professional Sales Agent",
    instructions= instruction_professional_sales_agent,
    model = "openai/gpt-4o-mini"
)

async def main():
    result = Runner.run_streamed(agent1, input="Write a cold sales email")
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end="", flush=True)


asyncio.run(main())
