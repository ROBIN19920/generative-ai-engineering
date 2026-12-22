"""Generate notes and a quiz concurrently, then merge both outputs."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from common import get_llm

SAMPLE_DOCUMENT = """Urban trees cool streets by providing shade and releasing water vapor. They can absorb some air pollutants, reduce stormwater runoff, and provide habitat for birds and insects. Tree benefits depend on species, health, soil, and maintenance. Cities should select diverse native or climate-suited species and budget for watering and care."""


def build_chain(model=None):
    llm = model if model is not None else get_llm()
    notes = PromptTemplate.from_template("Make short, simple notes from this document:\n{document}") | llm | StrOutputParser()
    quiz = PromptTemplate.from_template("Write five short question-and-answer pairs from this document:\n{document}") | llm | StrOutputParser()
    branches = RunnableParallel({"notes": notes, "quiz": quiz})
    merge = PromptTemplate.from_template("Combine these notes and quiz into one clear learning handout.\nNotes:\n{notes}\nQuiz:\n{quiz}") | llm | StrOutputParser()
    return branches | merge


def main() -> None:
    document = input("Paste a document (press Enter for sample): ").strip() or SAMPLE_DOCUMENT
    try:
        chain = build_chain()
        chain.get_graph().print_ascii()
        print(chain.invoke({"document": document}))
    except Exception as exc:
        raise SystemExit(f"Could not complete the parallel chain: {exc}") from exc


if __name__ == "__main__":
    main()
