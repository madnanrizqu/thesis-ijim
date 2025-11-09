# Combined Analysis Report

Generated: 2025-11-01 07:32:32

**LLMs:** Multiple (4 models) | **Research Question:** rq1_mobile_lang

## Summary (First Attempt Only)

Total comparisons: 16

* Test-driven (TD) results were better in 12 out of 16 comparisons (75.0%)
* Test-driven (TD) results were same in 4 out of 16 comparisons (25.0%)
* Test-driven (TD) results were worse in 0 out of 16 comparisons (0.0%)

### Accuracy Statistics

* Total increase: 35.56
* Average increase: 2.22 (95% CI: [1.22, 3.23])
* Median increase: 2.24
* Standard deviation: 1.88
* Range: 0.00 to 6.06
* Interquartile range: 0.47 to 3.47
* Benchmarks improved: 12 (75.0%)
* Benchmarks worsened: 0 (0.0%)
* Benchmarks unchanged: 4 (25.0%)
* Average improvement percentage: 4.25%

#### Statistical Tests

* **Normality Test (Shapiro-Wilk)**: statistic=0.9284, p-value=0.2296, Normal=Yes
* **Paired t-test**: statistic=4.7207, p-value=0.0003
* **Effect Size (Cohen's d)**: 0.3974 (small effect)
* **Interpretation**: Results are highly significant (p < 0.001)

#### Top 5 Increases

* mbpp_swift_chatgpt4omini_combined: 68.94 → 75.00 (change: +6.06)
* human_eval_java_chatgpt4omini_combined: 71.52 → 75.95 (change: +4.43)
* mbpp_swift_qwen25coder32b_combined: 72.47 → 76.77 (change: +4.30)
* mbpp_swift_chatgpt4o_combined: 74.75 → 78.54 (change: +3.79)
* mbpp_java_chatgpt4omini_combined: 62.18 → 65.54 (change: +3.36)

#### Top 5 Regressions

* human_eval_java_qwen25coder14b_combined: 79.11 → 79.11 (change: +0.00)
* human_eval_java_qwen25coder32b_combined: 80.38 → 80.38 (change: +0.00)
* human_eval_swift_chatgpt4o_combined: 83.54 → 83.54 (change: +0.00)
* human_eval_swift_qwen25coder32b_combined: 79.75 → 79.75 (change: +0.00)
* human_eval_swift_qwen25coder14b_combined: 75.95 → 76.58 (change: +0.63)

## Summary (With Remediation)

Total comparisons: 16

* Test-driven (TD) results were better in 11 out of 16 comparisons (68.8%)
* Test-driven (TD) results were same in 2 out of 16 comparisons (12.5%)
* Test-driven (TD) results were worse in 3 out of 16 comparisons (18.8%)

### Accuracy Statistics (With Remediation)

* Total increase: 31.77
* Average increase: 1.99 (95% CI: [0.92, 3.05])
* Median increase: 2.05
* Standard deviation: 2.01
* Range: -0.64 to 5.31
* Interquartile range: 0.00 to 3.50
* Benchmarks improved: 11 (68.8%)
* Benchmarks worsened: 3 (18.8%)
* Benchmarks unchanged: 2 (12.5%)
* Average improvement percentage: 4.09%
* Average regression percentage: -0.73%

#### Statistical Tests

* **Normality Test (Shapiro-Wilk)**: statistic=0.9317, p-value=0.2595, Normal=Yes
* **Paired t-test**: statistic=3.9593, p-value=0.0013
* **Effect Size (Cohen's d)**: 0.2912 (small effect)
* **Interpretation**: Results are very significant (p < 0.01)

#### Top 5 Increases (With Remediation)

* mbpp_swift_qwen25coder32b_combined: 79.29 → 84.60 (change: +5.31)
* mbpp_swift_chatgpt4o_combined: 83.33 → 87.88 (change: +4.55)
* mbpp_swift_chatgpt4omini_combined: 75.25 → 79.80 (change: +4.55)
* mbpp_java_chatgpt4o_combined: 72.02 → 75.91 (change: +3.89)
* mbpp_java_qwen25coder14b_combined: 64.51 → 67.88 (change: +3.37)

#### Top 5 Regressions (With Remediation)

* human_eval_java_qwen25coder32b_combined: 84.18 → 83.54 (change: -0.64)
* human_eval_swift_chatgpt4o_combined: 90.51 → 89.87 (change: -0.64)
* human_eval_java_chatgpt4o_combined: 85.44 → 84.81 (change: -0.63)
* human_eval_java_chatgpt4omini_combined: 80.38 → 80.38 (change: +0.00)
* human_eval_java_qwen25coder14b_combined: 79.11 → 79.11 (change: +0.00)

## Detailed Comparisons (First Attempt Only)

### human_eval_java_chatgpt4o_combined vs human_eval_java_chatgpt4o_combined_td

Accuracy comparison: **TD is better** - 80.38 vs 78.48

Test counts:
* Base: {'success': 124, 'fail': 25, 'error': 9, 'generation_errors': 0, 'test_errors': 9}
* TD: {'success': 127, 'fail': 24, 'error': 7, 'generation_errors': 0, 'test_errors': 7}
* Difference: {'success': 3, 'fail': -1, 'error': -2, 'generation_errors': 0, 'test_errors': -2}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 75
* task_id: 81
* task_id: 102
* task_id: 130
* task_id: 141
* task_id: 162

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 65
* task_id: 129
* task_id: 154

---

### human_eval_java_chatgpt4omini_combined vs human_eval_java_chatgpt4omini_combined_td

Accuracy comparison: **TD is better** - 75.95 vs 71.52

Test counts:
* Base: {'success': 113, 'fail': 36, 'error': 9, 'generation_errors': 0, 'test_errors': 9}
* TD: {'success': 120, 'fail': 30, 'error': 8, 'generation_errors': 0, 'test_errors': 8}
* Difference: {'success': 7, 'fail': -6, 'error': -1, 'generation_errors': 0, 'test_errors': -1}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 11
* task_id: 34
* task_id: 36
* task_id: 75
* task_id: 79
* task_id: 84
* task_id: 111
* task_id: 118
* task_id: 140
* task_id: 141
* task_id: 146
* task_id: 151

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 27
* task_id: 64
* task_id: 68
* task_id: 93
* task_id: 98

---

### human_eval_java_qwen25coder14b_combined vs human_eval_java_qwen25coder14b_combined_td

Accuracy comparison: **TD is same** - 79.11 vs 79.11

Test counts:
* Base: {'success': 125, 'fail': 28, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* TD: {'success': 125, 'fail': 28, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* Difference: {'success': 0, 'fail': 0, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 74
* task_id: 154

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 115
* task_id: 120

---

### human_eval_java_qwen25coder32b_combined vs human_eval_java_qwen25coder32b_combined_td

Accuracy comparison: **TD is same** - 80.38 vs 80.38

Test counts:
* Base: {'success': 127, 'fail': 28, 'error': 3, 'generation_errors': 0, 'test_errors': 3}
* TD: {'success': 127, 'fail': 26, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* Difference: {'success': 0, 'fail': -2, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 79
* task_id: 105
* task_id: 146

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 68
* task_id: 129
* task_id: 154

---

### human_eval_swift_chatgpt4o_combined vs human_eval_swift_chatgpt4o_combined_td

Accuracy comparison: **TD is same** - 83.54 vs 83.54

Test counts:
* Base: {'success': 132, 'fail': 20, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* TD: {'success': 132, 'fail': 20, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* Difference: {'success': 0, 'fail': 0, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 94
* task_id: 110

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 135
* task_id: 153

---

### human_eval_swift_chatgpt4omini_combined vs human_eval_swift_chatgpt4omini_combined_td

Accuracy comparison: **TD is better** - 75.95 vs 74.68

Test counts:
* Base: {'success': 118, 'fail': 35, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* TD: {'success': 120, 'fail': 30, 'error': 8, 'generation_errors': 0, 'test_errors': 8}
* Difference: {'success': 2, 'fail': -5, 'error': 3, 'generation_errors': 0, 'test_errors': 3}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 10
* task_id: 26
* task_id: 67
* task_id: 84
* task_id: 91
* task_id: 116
* task_id: 143

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 9
* task_id: 99
* task_id: 117
* task_id: 150
* task_id: 161

---

### human_eval_swift_qwen25coder14b_combined vs human_eval_swift_qwen25coder14b_combined_td

Accuracy comparison: **TD is better** - 76.58 vs 75.95

Test counts:
* Base: {'success': 120, 'fail': 32, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* TD: {'success': 121, 'fail': 30, 'error': 7, 'generation_errors': 0, 'test_errors': 7}
* Difference: {'success': 1, 'fail': -2, 'error': 1, 'generation_errors': 0, 'test_errors': 1}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 74
* task_id: 89
* task_id: 108
* task_id: 115
* task_id: 144

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 76
* task_id: 90
* task_id: 141
* task_id: 143

---

### human_eval_swift_qwen25coder32b_combined vs human_eval_swift_qwen25coder32b_combined_td

Accuracy comparison: **TD is same** - 79.75 vs 79.75

Test counts:
* Base: {'success': 126, 'fail': 30, 'error': 2, 'generation_errors': 0, 'test_errors': 2}
* TD: {'success': 126, 'fail': 30, 'error': 2, 'generation_errors': 0, 'test_errors': 2}
* Difference: {'success': 0, 'fail': 0, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 110
* task_id: 153

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 40
* task_id: 94
* task_id: 126

---

### mbpp_java_chatgpt4o_combined vs mbpp_java_chatgpt4o_combined_td

Accuracy comparison: **TD is better** - 71.24 vs 68.65

Test counts:
* Base: {'success': 265, 'fail': 72, 'error': 49, 'generation_errors': 0, 'test_errors': 49}
* TD: {'success': 275, 'fail': 69, 'error': 42, 'generation_errors': 0, 'test_errors': 42}
* Difference: {'success': 10, 'fail': -3, 'error': -7, 'generation_errors': 0, 'test_errors': -7}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 130
* task_id: 264
* task_id: 279
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 426
* task_id: 437
* task_id: 584
* task_id: 610
* task_id: 615
* task_id: 627
* task_id: 723

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 63
* task_id: 459
* task_id: 756
* task_id: 787

---

### mbpp_java_chatgpt4omini_combined vs mbpp_java_chatgpt4omini_combined_td

Accuracy comparison: **TD is better** - 65.54 vs 62.18

Test counts:
* Base: {'success': 240, 'fail': 103, 'error': 43, 'generation_errors': 0, 'test_errors': 43}
* TD: {'success': 253, 'fail': 103, 'error': 30, 'generation_errors': 0, 'test_errors': 30}
* Difference: {'success': 13, 'fail': 0, 'error': -13, 'generation_errors': 0, 'test_errors': -13}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 61
* task_id: 80
* task_id: 92
* task_id: 102
* task_id: 103
* task_id: 244
* task_id: 286
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 426
* task_id: 437
* task_id: 557
* task_id: 564
* task_id: 572
* task_id: 584
* task_id: 627
* task_id: 724
* task_id: 784
* task_id: 801

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 84
* task_id: 247
* task_id: 291
* task_id: 450
* task_id: 555
* task_id: 622
* task_id: 776

---

### mbpp_java_qwen25coder14b_combined vs mbpp_java_qwen25coder14b_combined_td

Accuracy comparison: **TD is better** - 67.36 vs 64.25

Test counts:
* Base: {'success': 248, 'fail': 98, 'error': 40, 'generation_errors': 0, 'test_errors': 40}
* TD: {'success': 260, 'fail': 79, 'error': 47, 'generation_errors': 0, 'test_errors': 47}
* Difference: {'success': 12, 'fail': -19, 'error': 7, 'generation_errors': 0, 'test_errors': 7}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 92
* task_id: 102
* task_id: 132
* task_id: 286
* task_id: 291
* task_id: 306
* task_id: 308
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 437
* task_id: 439
* task_id: 592
* task_id: 615
* task_id: 635
* task_id: 731
* task_id: 735
* task_id: 739
* task_id: 756
* task_id: 759
* task_id: 760

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 20
* task_id: 61
* task_id: 94
* task_id: 164
* task_id: 274
* task_id: 453
* task_id: 610
* task_id: 628
* task_id: 721

---

### mbpp_java_qwen25coder32b_combined vs mbpp_java_qwen25coder32b_combined_td

Accuracy comparison: **TD is better** - 69.95 vs 67.10

Test counts:
* Base: {'success': 259, 'fail': 81, 'error': 46, 'generation_errors': 0, 'test_errors': 46}
* TD: {'success': 270, 'fail': 84, 'error': 32, 'generation_errors': 0, 'test_errors': 32}
* Difference: {'success': 11, 'fail': 3, 'error': -14, 'generation_errors': 0, 'test_errors': -14}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 103
* task_id: 109
* task_id: 132
* task_id: 223
* task_id: 230
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 437
* task_id: 572
* task_id: 583
* task_id: 584
* task_id: 640
* task_id: 731
* task_id: 735
* task_id: 759
* task_id: 777

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 63
* task_id: 94
* task_id: 120
* task_id: 264
* task_id: 286
* task_id: 409
* task_id: 564

---

### mbpp_swift_chatgpt4o_combined vs mbpp_swift_chatgpt4o_combined_td

Accuracy comparison: **TD is better** - 78.54 vs 74.75

Test counts:
* Base: {'success': 296, 'fail': 79, 'error': 21, 'generation_errors': 0, 'test_errors': 21}
* TD: {'success': 311, 'fail': 68, 'error': 17, 'generation_errors': 0, 'test_errors': 17}
* Difference: {'success': 15, 'fail': -11, 'error': -4, 'generation_errors': 0, 'test_errors': -4}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 20
* task_id: 72
* task_id: 119
* task_id: 249
* task_id: 252
* task_id: 265
* task_id: 295
* task_id: 305
* task_id: 306
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 413
* task_id: 437
* task_id: 439
* task_id: 442
* task_id: 572
* task_id: 603
* task_id: 627
* task_id: 630
* task_id: 640
* task_id: 723
* task_id: 740
* task_id: 783
* task_id: 802

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 101
* task_id: 130
* task_id: 230
* task_id: 271
* task_id: 444
* task_id: 474
* task_id: 581
* task_id: 623
* task_id: 628
* task_id: 800

---

### mbpp_swift_chatgpt4omini_combined vs mbpp_swift_chatgpt4omini_combined_td

Accuracy comparison: **TD is better** - 75.00 vs 68.94

Test counts:
* Base: {'success': 273, 'fail': 104, 'error': 19, 'generation_errors': 0, 'test_errors': 19}
* TD: {'success': 297, 'fail': 80, 'error': 19, 'generation_errors': 0, 'test_errors': 19}
* Difference: {'success': 24, 'fail': -24, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 69
* task_id: 71
* task_id: 102
* task_id: 106
* task_id: 132
* task_id: 228
* task_id: 249
* task_id: 255
* task_id: 265
* task_id: 279
* task_id: 295
* task_id: 305
* task_id: 392
* task_id: 396
* task_id: 411
* task_id: 421
* task_id: 424
* task_id: 426
* task_id: 437
* task_id: 459
* task_id: 478
* task_id: 576
* task_id: 610
* task_id: 622
* task_id: 627
* task_id: 640
* task_id: 723
* task_id: 765
* task_id: 767
* task_id: 783

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 239
* task_id: 253
* task_id: 291
* task_id: 297
* task_id: 450
* task_id: 577

---

### mbpp_swift_qwen25coder14b_combined vs mbpp_swift_qwen25coder14b_combined_td

Accuracy comparison: **TD is better** - 72.73 vs 71.46

Test counts:
* Base: {'success': 283, 'fail': 92, 'error': 21, 'generation_errors': 0, 'test_errors': 21}
* TD: {'success': 288, 'fail': 90, 'error': 18, 'generation_errors': 0, 'test_errors': 18}
* Difference: {'success': 5, 'fail': -2, 'error': -3, 'generation_errors': 0, 'test_errors': -3}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 100
* task_id: 102
* task_id: 113
* task_id: 132
* task_id: 265
* task_id: 268
* task_id: 299
* task_id: 305
* task_id: 308
* task_id: 390
* task_id: 396
* task_id: 421
* task_id: 437
* task_id: 464
* task_id: 465
* task_id: 627
* task_id: 630
* task_id: 644
* task_id: 732
* task_id: 737
* task_id: 767
* task_id: 783
* task_id: 785
* task_id: 788

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 61
* task_id: 65
* task_id: 239
* task_id: 244
* task_id: 255
* task_id: 271
* task_id: 283
* task_id: 413
* task_id: 444
* task_id: 592
* task_id: 593
* task_id: 603
* task_id: 607
* task_id: 623
* task_id: 752
* task_id: 759
* task_id: 770
* task_id: 771
* task_id: 802

---

### mbpp_swift_qwen25coder32b_combined vs mbpp_swift_qwen25coder32b_combined_td

Accuracy comparison: **TD is better** - 76.77 vs 72.47

Test counts:
* Base: {'success': 287, 'fail': 85, 'error': 24, 'generation_errors': 0, 'test_errors': 24}
* TD: {'success': 304, 'fail': 75, 'error': 17, 'generation_errors': 0, 'test_errors': 17}
* Difference: {'success': 17, 'fail': -10, 'error': -7, 'generation_errors': 0, 'test_errors': -7}

**Improvements** - Tests that passed in TD but failed/errored in Base:
* task_id: 84
* task_id: 102
* task_id: 116
* task_id: 165
* task_id: 252
* task_id: 265
* task_id: 286
* task_id: 295
* task_id: 299
* task_id: 305
* task_id: 306
* task_id: 390
* task_id: 396
* task_id: 437
* task_id: 443
* task_id: 444
* task_id: 572
* task_id: 630
* task_id: 640
* task_id: 748
* task_id: 755
* task_id: 785

**Regressions** - Tests that passed in Base but failed/errored in TD:
* task_id: 391
* task_id: 440
* task_id: 607
* task_id: 735
* task_id: 776

---

## Detailed Comparisons (With Remediation)

### human_eval_java_chatgpt4o_combined vs human_eval_java_chatgpt4o_combined_td

Accuracy comparison (with remediation): **TD is worse** - 84.81 vs 85.44

Test counts (with remediation):
* Base: {'success': 135, 'fail': 17, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* TD: {'success': 134, 'fail': 18, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* Difference: {'success': -1, 'fail': 1, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 75
* task_id: 102
* task_id: 130

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 91
* task_id: 101
* task_id: 154
* task_id: 163

---

### human_eval_java_chatgpt4omini_combined vs human_eval_java_chatgpt4omini_combined_td

Accuracy comparison (with remediation): **TD is same** - 80.38 vs 80.38

Test counts (with remediation):
* Base: {'success': 127, 'fail': 26, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* TD: {'success': 127, 'fail': 26, 'error': 5, 'generation_errors': 0, 'test_errors': 5}
* Difference: {'success': 0, 'fail': 0, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 75
* task_id: 84
* task_id: 111
* task_id: 140

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 65
* task_id: 93
* task_id: 98
* task_id: 156

---

### human_eval_java_qwen25coder14b_combined vs human_eval_java_qwen25coder14b_combined_td

Accuracy comparison (with remediation): **TD is same** - 79.11 vs 79.11

Test counts (with remediation):
* Base: {'success': 125, 'fail': 33, 'error': 0, 'generation_errors': 0, 'test_errors': 0}
* TD: {'success': 125, 'fail': 33, 'error': 0, 'generation_errors': 0, 'test_errors': 0}
* Difference: {'success': 0, 'fail': 0, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 74
* task_id: 154

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 115
* task_id: 120

---

### human_eval_java_qwen25coder32b_combined vs human_eval_java_qwen25coder32b_combined_td

Accuracy comparison (with remediation): **TD is worse** - 83.54 vs 84.18

Test counts (with remediation):
* Base: {'success': 133, 'fail': 21, 'error': 4, 'generation_errors': 0, 'test_errors': 4}
* TD: {'success': 132, 'fail': 20, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* Difference: {'success': -1, 'fail': -1, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 83
* task_id: 105

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 108
* task_id: 129
* task_id: 154

---

### human_eval_swift_chatgpt4o_combined vs human_eval_swift_chatgpt4o_combined_td

Accuracy comparison (with remediation): **TD is worse** - 89.87 vs 90.51

Test counts (with remediation):
* Base: {'success': 143, 'fail': 13, 'error': 2, 'generation_errors': 0, 'test_errors': 2}
* TD: {'success': 142, 'fail': 15, 'error': 1, 'generation_errors': 0, 'test_errors': 1}
* Difference: {'success': -1, 'fail': 2, 'error': -1, 'generation_errors': 0, 'test_errors': -1}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 94
* task_id: 96
* task_id: 110

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 39
* task_id: 91
* task_id: 153
* task_id: 163

---

### human_eval_swift_chatgpt4omini_combined vs human_eval_swift_chatgpt4omini_combined_td

Accuracy comparison (with remediation): **TD is better** - 81.65 vs 79.11

Test counts (with remediation):
* Base: {'success': 125, 'fail': 31, 'error': 2, 'generation_errors': 0, 'test_errors': 2}
* TD: {'success': 129, 'fail': 26, 'error': 3, 'generation_errors': 0, 'test_errors': 3}
* Difference: {'success': 4, 'fail': -5, 'error': 1, 'generation_errors': 0, 'test_errors': 1}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 67
* task_id: 84
* task_id: 116
* task_id: 143
* task_id: 154
* task_id: 163

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 99
* task_id: 161

---

### human_eval_swift_qwen25coder14b_combined vs human_eval_swift_qwen25coder14b_combined_td

Accuracy comparison (with remediation): **TD is better** - 80.38 vs 79.11

Test counts (with remediation):
* Base: {'success': 125, 'fail': 30, 'error': 3, 'generation_errors': 0, 'test_errors': 3}
* TD: {'success': 127, 'fail': 28, 'error': 3, 'generation_errors': 0, 'test_errors': 3}
* Difference: {'success': 2, 'fail': -2, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 74
* task_id: 89
* task_id: 108
* task_id: 115
* task_id: 162

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 10
* task_id: 76
* task_id: 141

---

### human_eval_swift_qwen25coder32b_combined vs human_eval_swift_qwen25coder32b_combined_td

Accuracy comparison (with remediation): **TD is better** - 87.34 vs 86.08

Test counts (with remediation):
* Base: {'success': 136, 'fail': 21, 'error': 1, 'generation_errors': 0, 'test_errors': 1}
* TD: {'success': 138, 'fail': 19, 'error': 1, 'generation_errors': 0, 'test_errors': 1}
* Difference: {'success': 2, 'fail': -2, 'error': 0, 'generation_errors': 0, 'test_errors': 0}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 110
* task_id: 125

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 118

---

### mbpp_java_chatgpt4o_combined vs mbpp_java_chatgpt4o_combined_td

Accuracy comparison (with remediation): **TD is better** - 75.91 vs 72.02

Test counts (with remediation):
* Base: {'success': 278, 'fail': 61, 'error': 47, 'generation_errors': 0, 'test_errors': 47}
* TD: {'success': 293, 'fail': 50, 'error': 43, 'generation_errors': 0, 'test_errors': 43}
* Difference: {'success': 15, 'fail': -11, 'error': -4, 'generation_errors': 0, 'test_errors': -4}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 264
* task_id: 390
* task_id: 396
* task_id: 409
* task_id: 411
* task_id: 437
* task_id: 442
* task_id: 452
* task_id: 584
* task_id: 603
* task_id: 610
* task_id: 615
* task_id: 627
* task_id: 630
* task_id: 638
* task_id: 723
* task_id: 750

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 94
* task_id: 255
* task_id: 756

---

### mbpp_java_chatgpt4omini_combined vs mbpp_java_chatgpt4omini_combined_td

Accuracy comparison (with remediation): **TD is better** - 68.91 vs 66.84

Test counts (with remediation):
* Base: {'success': 258, 'fail': 102, 'error': 26, 'generation_errors': 0, 'test_errors': 26}
* TD: {'success': 266, 'fail': 101, 'error': 19, 'generation_errors': 0, 'test_errors': 19}
* Difference: {'success': 8, 'fail': -1, 'error': -7, 'generation_errors': 0, 'test_errors': -7}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 74
* task_id: 92
* task_id: 94
* task_id: 102
* task_id: 138
* task_id: 264
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 437
* task_id: 584
* task_id: 627
* task_id: 638
* task_id: 724
* task_id: 750
* task_id: 801

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 72
* task_id: 84
* task_id: 247
* task_id: 285
* task_id: 450
* task_id: 622
* task_id: 738
* task_id: 776

---

### mbpp_java_qwen25coder14b_combined vs mbpp_java_qwen25coder14b_combined_td

Accuracy comparison (with remediation): **TD is better** - 67.88 vs 64.51

Test counts (with remediation):
* Base: {'success': 249, 'fail': 137, 'error': 0, 'generation_errors': 0, 'test_errors': 0}
* TD: {'success': 262, 'fail': 122, 'error': 2, 'generation_errors': 0, 'test_errors': 2}
* Difference: {'success': 13, 'fail': -15, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 92
* task_id: 102
* task_id: 103
* task_id: 132
* task_id: 286
* task_id: 291
* task_id: 306
* task_id: 308
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 437
* task_id: 439
* task_id: 592
* task_id: 615
* task_id: 635
* task_id: 731
* task_id: 735
* task_id: 738
* task_id: 739
* task_id: 756
* task_id: 759
* task_id: 760

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 20
* task_id: 61
* task_id: 94
* task_id: 164
* task_id: 264
* task_id: 274
* task_id: 453
* task_id: 610
* task_id: 628
* task_id: 721

---

### mbpp_java_qwen25coder32b_combined vs mbpp_java_qwen25coder32b_combined_td

Accuracy comparison (with remediation): **TD is better** - 73.58 vs 70.73

Test counts (with remediation):
* Base: {'success': 273, 'fail': 68, 'error': 45, 'generation_errors': 0, 'test_errors': 45}
* TD: {'success': 284, 'fail': 55, 'error': 47, 'generation_errors': 0, 'test_errors': 47}
* Difference: {'success': 11, 'fail': -13, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 109
* task_id: 132
* task_id: 228
* task_id: 256
* task_id: 295
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 572
* task_id: 583
* task_id: 584
* task_id: 640
* task_id: 777
* task_id: 802

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 63
* task_id: 94
* task_id: 120
* task_id: 409

---

### mbpp_swift_chatgpt4o_combined vs mbpp_swift_chatgpt4o_combined_td

Accuracy comparison (with remediation): **TD is better** - 87.88 vs 83.33

Test counts (with remediation):
* Base: {'success': 330, 'fail': 56, 'error': 10, 'generation_errors': 0, 'test_errors': 10}
* TD: {'success': 348, 'fail': 36, 'error': 12, 'generation_errors': 0, 'test_errors': 12}
* Difference: {'success': 18, 'fail': -20, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 87
* task_id: 102
* task_id: 262
* task_id: 265
* task_id: 295
* task_id: 305
* task_id: 306
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 439
* task_id: 440
* task_id: 442
* task_id: 585
* task_id: 603
* task_id: 610
* task_id: 626
* task_id: 627
* task_id: 630
* task_id: 723
* task_id: 755
* task_id: 802

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 419
* task_id: 444
* task_id: 581
* task_id: 749

---

### mbpp_swift_chatgpt4omini_combined vs mbpp_swift_chatgpt4omini_combined_td

Accuracy comparison (with remediation): **TD is better** - 79.80 vs 75.25

Test counts (with remediation):
* Base: {'success': 298, 'fail': 82, 'error': 16, 'generation_errors': 0, 'test_errors': 16}
* TD: {'success': 316, 'fail': 62, 'error': 18, 'generation_errors': 0, 'test_errors': 18}
* Difference: {'success': 18, 'fail': -20, 'error': 2, 'generation_errors': 0, 'test_errors': 2}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 102
* task_id: 106
* task_id: 228
* task_id: 249
* task_id: 255
* task_id: 265
* task_id: 279
* task_id: 295
* task_id: 305
* task_id: 396
* task_id: 411
* task_id: 421
* task_id: 459
* task_id: 464
* task_id: 478
* task_id: 572
* task_id: 585
* task_id: 610
* task_id: 627
* task_id: 633
* task_id: 640
* task_id: 723
* task_id: 737
* task_id: 755
* task_id: 783

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 72
* task_id: 291
* task_id: 296
* task_id: 297
* task_id: 405
* task_id: 413
* task_id: 564

---

### mbpp_swift_qwen25coder14b_combined vs mbpp_swift_qwen25coder14b_combined_td

Accuracy comparison (with remediation): **TD is better** - 75.76 vs 73.74

Test counts (with remediation):
* Base: {'success': 292, 'fail': 97, 'error': 7, 'generation_errors': 0, 'test_errors': 7}
* TD: {'success': 300, 'fail': 90, 'error': 6, 'generation_errors': 0, 'test_errors': 6}
* Difference: {'success': 8, 'fail': -7, 'error': -1, 'generation_errors': 0, 'test_errors': -1}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 100
* task_id: 102
* task_id: 113
* task_id: 132
* task_id: 265
* task_id: 268
* task_id: 299
* task_id: 305
* task_id: 390
* task_id: 396
* task_id: 421
* task_id: 437
* task_id: 464
* task_id: 585
* task_id: 627
* task_id: 630
* task_id: 644
* task_id: 732
* task_id: 737
* task_id: 767
* task_id: 783
* task_id: 785
* task_id: 788

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 61
* task_id: 65
* task_id: 69
* task_id: 239
* task_id: 244
* task_id: 255
* task_id: 413
* task_id: 444
* task_id: 592
* task_id: 593
* task_id: 603
* task_id: 607
* task_id: 742
* task_id: 752
* task_id: 802

---

### mbpp_swift_qwen25coder32b_combined vs mbpp_swift_qwen25coder32b_combined_td

Accuracy comparison (with remediation): **TD is better** - 84.60 vs 79.29

Test counts (with remediation):
* Base: {'success': 314, 'fail': 59, 'error': 23, 'generation_errors': 0, 'test_errors': 23}
* TD: {'success': 335, 'fail': 39, 'error': 22, 'generation_errors': 0, 'test_errors': 22}
* Difference: {'success': 21, 'fail': -20, 'error': -1, 'generation_errors': 0, 'test_errors': -1}

**Improvements with Remediation** - Tests that passed in TD but failed/errored in Base:
* task_id: 84
* task_id: 102
* task_id: 116
* task_id: 249
* task_id: 252
* task_id: 265
* task_id: 286
* task_id: 294
* task_id: 295
* task_id: 297
* task_id: 299
* task_id: 305
* task_id: 390
* task_id: 396
* task_id: 411
* task_id: 417
* task_id: 443
* task_id: 444
* task_id: 572
* task_id: 585
* task_id: 603
* task_id: 630
* task_id: 635
* task_id: 640
* task_id: 783
* task_id: 785

**Regressions with Remediation** - Tests that passed in Base but failed/errored in TD:
* task_id: 440
* task_id: 607
* task_id: 724
* task_id: 737
* task_id: 776

---

## Incomplete Directories Analysis

**Completion Status:** 16/16 directories (100.0%)

🎉 **All directories are complete!** No re-execution needed.

## Experiment Metadata

**LLM Configuration:**
- Configuration Keys: CHATGPT_4O, CHATGPT_4O_MINI, QWEN_14B_CODER, QWEN_2_5_CODER_32B
- Model Name: openai/gpt-4o-2024-11-20
**Dataset Configuration:**
- Research Question: rq1_mobile_lang
- Dataset Coverage: 1.0 (100.0% of problems)

