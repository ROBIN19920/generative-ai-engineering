"""Create a report, then summarize it through sequential LCEL stages."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda
from common import get_llm


def build_chain(model=None):
    llm = model if model is not None else get_llm()
    report_prompt = PromptTemplate.from_template("Write a detailed, balanced report about {topic}.")
    summary_prompt = PromptTemplate.from_template("Summarize this report in five concise points:\n\n{report}")
    return report_prompt | llm | StrOutputParser() | RunnableLambda(lambda report: {"report": report}) | summary_prompt | llm | StrOutputParser()


def main() -> None:
    topic = input("Topic (default: Unemployment in India): ").strip() or "Unemployment in India"
    try:
        chain = build_chain()
        chain.get_graph().print_ascii()
        print(chain.invoke({"topic": topic}))
    except Exception as exc:
        raise SystemExit(f"Could not complete the sequential chain: {exc}") from exc


if __name__ == "__main__":
    main()
