
from server.evals.evaluators import score_by_category
from server.evals.executors import single_turn_with_mocks
from server.evals.run_evals import load_dataset, run_evals


run_evals(
    group_name="file-tools-selection",
    data=load_dataset("files.json"),
    executor=single_turn_with_mocks,
    evaluators={"tool_selection": score_by_category},
)
