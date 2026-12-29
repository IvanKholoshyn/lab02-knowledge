"""Експеримент: 5 запитів типів A-E у режимах oneshot, rag і agent.

Запити задані в eval/queries.json. Запуск: uv run python experiment.py
Результат: results/experiment.json. Правильність (0-2) оцінюють вручну.
"""

import json
import time
from pathlib import Path

from agent.loop import run_agent
from agent.reasoning import MODEL, get_client
from baseline import build_rag_prompt, one_shot_answer
from eval.citations import check_citations
from kb.tools import build_tools
from main import save_trace

PAUSE = 20  # секунд між запитами через ліміти безкоштовного рівня
OUT = Path("results") / "experiment.json"


def run_one(mode: str, query: str, tools) -> dict:
    before = tools.store.embedder.calls
    observations: list[str] = []
    extra: dict = {}
    if mode == "oneshot":
        answer, llm_calls = one_shot_answer(query), 1
    elif mode == "rag":
        prompt = build_rag_prompt(query, tools)
        observations = [prompt.split("FRAGMENTS:")[1]]
        response = get_client().models.generate_content(model=MODEL, contents=prompt)
        answer, llm_calls = response.text, 1
    else:
        state = run_agent(query, tools)
        answer, llm_calls = state.final_answer, state.llm_calls
        observations = [r["observation"] for r in state.trace if r["observation"]]
        embed = tools.store.embedder.calls - before
        extra = {"steps": state.step, "stop_reason": state.stop_reason,
                 "trace_file": str(save_trace(state, embed))}
        time.sleep(1)  # щоб імена трасувань не збігалися
    check = check_citations(answer, observations)
    return {"answer": answer, "llm_calls": llm_calls,
            "embedding_calls": tools.store.embedder.calls - before,
            "cited": check["cited"], "valid": check["valid"],
            "invalid": check["invalid"], **extra}


def main() -> None:
    queries = json.loads(Path("eval/queries.json").read_text(encoding="utf-8"))
    tools = build_tools()
    OUT.parent.mkdir(exist_ok=True)
    rows = []
    for kind, query in queries.items():
        for mode in ("oneshot", "rag", "agent"):
            print(f"\n=== {kind} / {mode}: {query}")
            row = {"type": kind, "query": query, "mode": mode, "model": MODEL}
            started = time.perf_counter()
            try:
                row.update(run_one(mode, query, tools))
            except Exception as exc:  # помилку зберігаємо, решта запусків триває
                row["error"] = str(exc)
                print("ERROR:", exc)
            row["seconds"] = round(time.perf_counter() - started, 2)
            rows.append(row)
            OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
            time.sleep(PAUSE)
    print(f"\nГотово: {OUT.resolve()}")


if __name__ == "__main__":
    main()
