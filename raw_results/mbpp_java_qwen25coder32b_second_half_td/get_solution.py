import sys
import os

# Add the thesis directory to Python path (same pattern as other rq1_mobile_lang scripts)
RQ1_MOBILE_LANG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.abspath(os.path.join(RQ1_MOBILE_LANG, ".."))
sys.path.append(ROOT_DIR)

from rq1_mobile_lang.get_solution_setup import GetSolutionSetup

# MBPP Java dataset: first half processed 0-192, second half starts at 193
START_INDEX = 193

setup = GetSolutionSetup(
    dataset_name="mbpp_java",
    language="java",
    llm_to_use="QWEN_2_5_CODER_32B",
    test_driven=True,
    directory_name="mbpp_java_qwen25coder32b_second_half_td",
    start_index=START_INDEX,
)
results, errors = setup.generate_solutions(ratio_of_rows="ALL")
