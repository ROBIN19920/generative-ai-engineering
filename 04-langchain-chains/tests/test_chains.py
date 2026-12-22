"""Offline tests for chain composition and routing."""
import json
import pytest
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from importlib import import_module
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

simple = import_module("02-simple-chain.simple_chain")
sequential = import_module("03-sequential-chain.sequential_chain")
parallel = import_module("04-parallel-chain.parallel_chain")
conditional = import_module("05-conditional-chain.conditional_chain")


def fake_model(prompt_value):
    prompt = prompt_value.to_string()
    if "Classify" in prompt:
        sentiment = "positive" if "excellent" in prompt.lower() else "negative"
        return AIMessage(content=json.dumps({"sentiment": sentiment}))
    if "five concise points" in prompt:
        return AIMessage(content="1. Summary from report")
    if "short, simple notes" in prompt:
        return AIMessage(content="Tree notes")
    if "question-and-answer" in prompt:
        return AIMessage(content="Q: Benefit? A: Shade.")
    if "Combine these notes" in prompt:
        return AIMessage(content="Combined handout")
    if "positive customer feedback" in prompt:
        return AIMessage(content="Thanks for the kind words!")
    if "negative customer feedback" in prompt:
        return AIMessage(content="Sorry this happened; we will help.")
    return AIMessage(content="Generated five facts")


MODEL = RunnableLambda(fake_model)


def test_simple_chain_composes_and_parses_text():
    assert simple.build_chain(MODEL).invoke({"topic": "cricket"}) == "Generated five facts"


def test_sequential_data_flows_into_summary():
    assert "Summary from report" in sequential.build_chain(MODEL).invoke({"topic": "employment"})


def test_parallel_branches_merge():
    assert parallel.build_chain(MODEL).invoke({"document": "Trees cool streets."}) == "Combined handout"


def test_conditional_routes_positive_and_negative_feedback():
    chain = conditional.build_chain(MODEL)
    assert chain.invoke("The service was excellent") == "Thanks for the kind words!"
    assert chain.invoke("The delivery was late") == "Sorry this happened; we will help."


def test_default_branch_fallback():
    from langchain_core.runnables import RunnableBranch
    branch = RunnableBranch((lambda value: value == "positive", RunnableLambda(lambda _: "positive")), RunnableLambda(lambda _: "fallback"))
    assert branch.invoke("unknown") == "fallback"


def test_feedback_pydantic_validation():
    parser = PydanticOutputParser(pydantic_object=conditional.Feedback)
    assert parser.parse('{"sentiment": "positive"}').sentiment == "positive"
    with pytest.raises(Exception):
        parser.parse('{"sentiment": "neutral"}')
