import sys
import os

# Add the thesis directory to Python path (same pattern as other rq1_mobile_lang scripts)
RQ1_MOBILE_LANG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.abspath(os.path.join(RQ1_MOBILE_LANG, ".."))
sys.path.append(ROOT_DIR)

from rq1_mobile_lang.get_solution_setup import GetSolutionSetup

# HumanEval Swift dataset: first half processed 0-78, second half starts at 79
START_INDEX = 79

setup = GetSolutionSetup(
    dataset_name="human_eval_swift",
    language="swift",
    llm_to_use="QWEN_2_5_CODER_32B",
    test_driven=True,
    directory_name="human_eval_swift_qwen25coder32b_second_half_td",
    start_index=START_INDEX,
)
results, errors = setup.generate_solutions(ratio_of_rows="ALL")
