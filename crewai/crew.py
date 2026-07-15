"""A minimal two-agent CrewAI crew, instrumented with AiOpsTaskReporter.
Run:

    python crew.py
"""

from __future__ import annotations

import os

from aiops_enabler import AiOpsClient
from aiops_reporter import AiOpsTaskReporter
from crewai import Agent, Crew, Task


def build_crew(reporter: AiOpsTaskReporter) -> Crew:
    researcher = Agent(
        role="Researcher",
        goal="Find a concise, accurate answer to the given question.",
        backstory="An efficient research assistant.",
    )
    writer = Agent(
        role="Writer",
        goal="Turn research notes into a one-paragraph summary.",
        backstory="A clear, concise technical writer.",
    )

    research_task = Task(
        description="Research: {question}",
        expected_output="A few bullet points of findings.",
        agent=researcher,
    )
    writing_task = Task(
        description="Summarize the research findings into one paragraph.",
        expected_output="A one-paragraph summary.",
        agent=writer,
        context=[research_task],
    )

    return Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        task_callback=reporter,
    )


def main() -> None:
    aiops_client = AiOpsClient(
        agent_key_id=os.environ["AIOPS_KEY_ID"],
        agent_secret=os.environ["AIOPS_SECRET"],
    )
    reporter = AiOpsTaskReporter(aiops_client, category="research")

    crew = build_crew(reporter)
    result = crew.kickoff(inputs={"question": "What is AIOps?"})
    print(result)

    aiops_client.close()


if __name__ == "__main__":
    main()
