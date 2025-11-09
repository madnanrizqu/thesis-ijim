import sys
import os

# Add the thesis directory to Python path (same pattern as other rq1_mobile_lang scripts)
RQ1_MOBILE_LANG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.abspath(os.path.join(RQ1_MOBILE_LANG, ".."))
sys.path.append(ROOT_DIR)

from rq1_mobile_lang.test_solution_setup import TestSolutionSetup
from solution_formatter_module import SolutionFormatter
from test_runner_module.main import TestRunner

# Setup - will automatically use second half results
setup = TestSolutionSetup(
    dataset_name="human_eval_java",
    llm_to_use="QWEN_2_5_CODER_32B",
    test_driven=True,
    directory_name="human_eval_java_qwen25coder32b_second_half_td",
    start_index=79,  # Match the start_index used in get_solution.py
)

# Format Solutions
formatter = SolutionFormatter("java")
setup.format_solutions(formatter)

# Configure
config = setup.get_base_config("java")
config.update(
    {
        # Test runner settings
        "needs_compilation": True,
        "test_runner_dir": os.path.join(ROOT_DIR, "languages/java"),
        "llm_output_file": "llm_output.java",
        "test_file": "llm_output_test.java",
        "test_runner_binary": "java",
        # language specific settings
        "compiler_binary": "javac",
        "compiler_args": ["-cp", ".:javatuples-1.2.jar"],
        "execution_args": ["-ea", "TestProblem"],
    }
)

# Execute Tests
runner = TestRunner(config)
runner.run()
