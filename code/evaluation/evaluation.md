# Evaluation

Cases: 500. PASS 500, REVIEW 0, FAIL 0.

Checks: (1) evidence: brief and performance retrieved, cited records exist and predate `as_of`; (2) reasoning: spend, rates and costs recomputed with independent SQL, comparison and test structure; (3) decision: eligibility, scope, ad and shared caps, secondary limit, budget reconciliation. LLM claim review: off.
PASS means these checks held. It does not prove the plan is optimal.

Submission file checks:

- header matches the contract: yes
- one row per scored case_id: yes
- UTF-8 with LF line endings: yes
- every _json cell is an array of objects: yes

| case_id | verdict | reason and steps |
| --- | --- | --- |
| case_36 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_37 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_38 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_41 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_43 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_44 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_46 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_47 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_48 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_49 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_50 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_52 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_54 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_55 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_57 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_58 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_59 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_60 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_61 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_62 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_63 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_64 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_65 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_67 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_68 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_70 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_71 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_72 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_73 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_74 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_75 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_76 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_77 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_78 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_80 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_81 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_82 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_83 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_85 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_86 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_87 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_88 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_89 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_90 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_91 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_93 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_94 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_99 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_100 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_101 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_102 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_103 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_106 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_107 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_109 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_111 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_112 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_113 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_114 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_115 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_116 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_117 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_118 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_119 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_121 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_122 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_123 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_124 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_126 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_127 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_128 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_129 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_131 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_132 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_133 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_134 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_135 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_138 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_139 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_140 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, guardrail, interpret, solve, facts, rationale_check, output] |
| case_141 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_142 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_143 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_145 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_147 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_148 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_149 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_150 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_151 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_152 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_153 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_155 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_156 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_157 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_158 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_160 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_161 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_162 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_164 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_165 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_166 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_168 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_169 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_170 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_171 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_172 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_173 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_175 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_176 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_177 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_178 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_179 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_180 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_182 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_183 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_184 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_188 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_189 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_190 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_191 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_192 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_193 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_195 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_196 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_197 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_198 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_199 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_200 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_201 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_202 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_205 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_207 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_208 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_209 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_210 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_211 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_212 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_213 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_214 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_215 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_216 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_217 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_218 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_219 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_221 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_222 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, self_check, interpret, solve, facts, rationale_check, output] |
| case_224 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_225 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_226 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_227 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_228 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_229 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_231 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_232 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_233 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_234 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_235 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_236 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_237 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_238 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_240 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, guardrail, interpret, solve, facts, rationale_check, output] |
| case_241 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_242 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_243 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_244 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_245 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_246 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_247 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_249 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_250 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_251 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_253 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_254 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_255 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_256 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_257 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_258 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_260 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_261 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_263 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_264 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_265 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_266 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_267 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_268 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_270 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_272 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_273 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_274 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_275 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_276 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_277 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_281 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_282 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_283 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_285 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_287 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_288 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_289 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_290 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_291 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_293 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_294 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_295 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_296 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_297 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_298 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_299 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_300 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_302 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, self_check, interpret, solve, facts, rationale_check, output] |
| case_303 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_304 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_305 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_306 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_307 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_308 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_309 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_311 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_312 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_313 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_314 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_315 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_316 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_317 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_318 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_319 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_320 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_322 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_323 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_325 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_326 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_327 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_328 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_329 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_330 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_331 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_332 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_333 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_334 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_335 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_336 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_337 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_339 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_340 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_342 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_343 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_346 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_347 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_348 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_349 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_350 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_351 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_352 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_353 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_354 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_355 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_358 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_359 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_360 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_361 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_362 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_364 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_365 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_366 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_367 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_370 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_371 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_372 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_374 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_375 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_376 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_377 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_378 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_379 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_380 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_382 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_383 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_384 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_385 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_386 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_387 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_388 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_389 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_390 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_391 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_392 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_393 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_394 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_395 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_396 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_397 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_398 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_399 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_400 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_401 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_402 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_404 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_406 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_407 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_408 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_409 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_411 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_412 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_413 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_414 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_415 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_416 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_417 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_418 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_419 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_421 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_422 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_423 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_424 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_425 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_426 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_427 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_429 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_430 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_431 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_432 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_433 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_434 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_435 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_436 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_437 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_438 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_440 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_441 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_442 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_443 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_444 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_446 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_447 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_448 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, guardrail, interpret, solve, facts, rationale_check, output] |
| case_449 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_450 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_451 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_452 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_453 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_454 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_455 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_456 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_457 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_458 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, self_check, interpret, solve, facts, rationale_check, output] |
| case_459 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_460 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_461 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_462 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_463 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_464 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_465 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_466 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_467 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_468 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_469 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_470 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_471 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_472 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_473 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_474 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, self_check, interpret, solve, facts, rationale_check, output] |
| case_477 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_479 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_480 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_481 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_482 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_483 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_484 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_485 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_486 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_487 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_488 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_490 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_491 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_492 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_494 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_495 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_497 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_498 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_499 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_500 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_501 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_502 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_503 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_505 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_507 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_510 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_512 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_513 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_514 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_515 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_516 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_517 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_518 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_519 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_520 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_521 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_522 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_523 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_525 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_526 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_528 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_529 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_531 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_532 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_533 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_534 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_535 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_536 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_537 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_538 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_539 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_541 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_542 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_543 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_544 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_545 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_546 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_547 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_548 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_550 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_551 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_552 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_553 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_554 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_555 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_556 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_557 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_559 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_561 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_562 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_565 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_567 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_568 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_569 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_570 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_571 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_572 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_573 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_574 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_575 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, guardrail, interpret, solve, facts, rationale_check, output] |
| case_576 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_577 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_578 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_579 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_580 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_581 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_582 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_584 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_585 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_586 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_587 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_588 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_589 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_590 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_591 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_592 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_593 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_595 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_596 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_597 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_598 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_599 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_600 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_601 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_602 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_603 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_604 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_605 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_606 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_607 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_608 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_609 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_610 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_611 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_612 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_613 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_614 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_617 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_618 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_619 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_620 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_621 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_622 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_624 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_625 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_626 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_627 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_628 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_629 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_631 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_632 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, self_check, interpret, solve, facts, rationale_check, output] |
| case_634 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_635 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_638 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_639 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, tool:inspect_creative, interpret, solve, facts, rationale_check, output] |
| case_640 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_641 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_642 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
| case_643 | PASS | evidence, arithmetic and limits checks passed [steps: request, tool:get_brief, tool:query_performance, tool:get_ab_tests, interpret, solve, facts, rationale_check, output] |
