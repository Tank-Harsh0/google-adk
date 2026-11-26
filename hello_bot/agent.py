from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.1-flash-lite',
    name='Hello_Agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
