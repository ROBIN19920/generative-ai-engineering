"""Classify customer feedback and route it to a matching response prompt."""
from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnableParallel, RunnablePassthrough
from common import get_llm


class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="Overall feedback sentiment")


def build_chain(model=None):
    llm = model if model is not None else get_llm()
    parser = PydanticOutputParser(pydantic_object=Feedback)
    classify_prompt = PromptTemplate(
        template="Classify the customer feedback as positive or negative.\n{format_instructions}\nFeedback: {feedback}",
        input_variables=["feedback"], partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    classifier = RunnableLambda(lambda value: {"feedback": value}) | classify_prompt | llm | parser
    positive = PromptTemplate.from_template("Write a warm, concise response to this positive customer feedback: {feedback}") | llm | StrOutputParser()
    negative = PromptTemplate.from_template("Write an empathetic, helpful response to this negative customer feedback: {feedback}") | llm | StrOutputParser()
    fallback = RunnableLambda(lambda value: "Thank you for sharing your feedback. Our team will review it.")
    routed = RunnableParallel({"feedback": RunnablePassthrough(), "sentiment": classifier})
    branch = RunnableBranch(
        (lambda value: value["sentiment"].sentiment == "positive", positive),
        (lambda value: value["sentiment"].sentiment == "negative", negative),
        fallback,
    )
    return routed | branch


def main() -> None:
    try:
        chain = build_chain()
        chain.get_graph().print_ascii()
        for feedback in ["The staff were kind and the service was excellent.", "My order arrived late and support did not help."]:
            print(f"\nFeedback: {feedback}\nResponse: {chain.invoke(feedback)}")
    except Exception as exc:
        raise SystemExit(f"Could not complete the conditional chain: {exc}") from exc


if __name__ == "__main__":
    main()
