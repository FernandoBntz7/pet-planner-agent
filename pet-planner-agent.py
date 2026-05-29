# Setup:
#   uv pip install "azure-ai-projects>=2.1.0" azure-identity
#
# Run options:
#   1) Activate venv, then run:
#      source .venv/bin/activate
#      python pet-planner-agent.py
#   2) Run directly with the project venv interpreter:
#      /Users/fernandobntz/Documents/Tuto-vs-code/.venv/bin/python pet-planner-agent.py

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://perlita-demo-resource.services.ai.azure.com/api/projects/perlita-demo"

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

my_agent = "Pet-Planner"
my_version = "1"

openai_client = project_client.get_openai_client()

# Reference the agent to get a response
response = openai_client.responses.create(
    input=[{"role": "user", "content": "Tell me what you can help with."}],
    extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
)

print(f"Response output: {response.output_text}")



