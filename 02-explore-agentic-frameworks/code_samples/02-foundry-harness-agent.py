"""Create and invoke a Microsoft Foundry prompt agent with the Copilot harness preview."""

import sys
from pathlib import Path
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import MicrosoftCopilotHarness, PromptAgentDefinition

# The shared auth helper lives at the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from course_auth import foundry_preflight

endpoint, model, credential = foundry_preflight()
agent_name = f"harness-demo-{uuid4().hex[:8]}"

try:
    with AIProjectClient(
        endpoint=endpoint,
        credential=credential,
        allow_preview=True,
    ) as project:
        agent = project.agents.create_version(
            agent_name=agent_name,
            definition=PromptAgentDefinition(
                model=model,
                instructions=(
                    "You are a flight assistant. Use your workspace tools to create "
                    "itinerary.md with a fictional flight from London to Paris, then "
                    "read the file and summarise the itinerary. Do not invent real bookings."
                ),
                harness=MicrosoftCopilotHarness(),
            ),
        )
        try:
            with project.get_openai_client(agent_name=agent.name) as client:
                conversation = client.conversations.create()
                try:
                    response = client.responses.create(
                        conversation=conversation.id,
                        input="Create and summarise the fictional itinerary.",
                    )
                    print(response.output_text)
                finally:
                    client.conversations.delete(conversation.id)
        finally:
            project.agents.delete(agent_name=agent.name)
finally:
    credential.close()
