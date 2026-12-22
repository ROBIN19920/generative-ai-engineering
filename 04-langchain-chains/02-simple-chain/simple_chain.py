"""Generate five interesting facts about a topic with a compact LCEL chain."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from common import get_llm


def build_chain(model=None):
    prompt = PromptTemplate.from_template(
        "Give five interesting, accurate facts about {topic}. Use a numbered list."
    )
    return prompt | (model if model is not None else get_llm()) | StrOutputParser()


def main() -> None:
    topic = input("Enter a topic (default: cricket): ").strip() or "cricket"
    try:
        chain = build_chain()
        chain.get_graph().print_ascii()
        print("\\nFive interesting facts\\n")
        print(chain.invoke({"topic": topic}))
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc
    except Exception as exc:
        raise SystemExit(f"The model request failed: {exc}") from exc


if __name__ == "__main__":
    main()
