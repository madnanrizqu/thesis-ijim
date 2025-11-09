import sys
import os

# Add the thesis directory to Python path (same pattern as other rq1_mobile_lang scripts)
RQ1_MOBILE_LANG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.abspath(os.path.join(RQ1_MOBILE_LANG, ".."))
sys.path.append(ROOT_DIR)

from rq1_mobile_lang.get_solution_setup import GetSolutionSetup

setup = GetSolutionSetup(
    dataset_name="human_eval_swift",
    language="swift",
    llm_to_use="CHATGPT_4O_MINI",
    directory_name="human_eval_swift_chatgpt4omini_td",
    test_driven=True,
)
results, errors = setup.generate_solutions()
