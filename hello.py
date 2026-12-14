from inspect_ai import Task, task, eval
from inspect_ai.dataset import Sample
from inspect_ai.solver import generate
from inspect_ai.scorer import includes

MODELS = [
    "google/gemma-4-31b-it",
    "google/gemini-3.5-flash-lite",
    "google/gemini-3.7-flash",
    "google/gemini-3.8-flash",
]

@task
def hello():
    return Task(
        dataset=[Sample(input="Reply with exactly the word: pong", target="pong")],
        solver=generate(),
        scorer=includes(),
    )

if __name__ == "__main__":
    eval(
        hello(),
        model=MODELS,
        max_connections=1,
    )