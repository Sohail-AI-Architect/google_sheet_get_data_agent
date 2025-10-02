from agents import Agent, Runner, set_tracing_disabled
from fetch_user_data.user_data import fetch_user_data, fetch_user_data_by_id
from my_config.config import MODEL
import rich 

set_tracing_disabled(disabled=True)

# Rishty Wali Agent
assistant = Agent(
    name="assistant",
    instructions="you are helpful assistant",
    model=MODEL,
    tools=[fetch_user_data, fetch_user_data_by_id]
)

# 🧪 Test input
result = Runner.run_sync(
    starting_agent=assistant,
    input="Mujhy user data do  list me ajay tu is mein sy id 5 ka list do ur only email do?"
)

rich.print(result.final_output)
