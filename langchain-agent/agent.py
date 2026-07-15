"""A minimal LangChain tool-using agent, instrumented with
AiOpsReportingHandler. Run:

    python agent.py "What's 47 * 12?"
"""

from __future__ import annotations

import os
import sys

from aiops_callback import AiOpsReportingHandler
from aiops_enabler import AiOpsClient
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI


@tool
def calculator(expression: str) -> str:
    """Evaluate a simple arithmetic expression, e.g. '47 * 12'."""
    return str(eval(expression, {"__builtins__": {}}))  # demo only; not for untrusted input


def build_agent() -> AgentExecutor:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant with access to a calculator tool."),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    )
    agent = create_tool_calling_agent(llm, [calculator], prompt)
    return AgentExecutor(agent=agent, tools=[calculator])


def main() -> None:
    question = sys.argv[1] if len(sys.argv) > 1 else "What's 47 * 12?"

    aiops_client = AiOpsClient(
        agent_key_id=os.environ["AIOPS_KEY_ID"],
        agent_secret=os.environ["AIOPS_SECRET"],
    )
    reporting_handler = AiOpsReportingHandler(aiops_client, category="other")

    executor = build_agent()
    result = executor.invoke({"input": question}, config={"callbacks": [reporting_handler]})
    print(result["output"])

    aiops_client.close()


if __name__ == "__main__":
    main()
