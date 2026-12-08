You are asked for a blind review of {COUNT} anonymous manuscripts. They are separate drafts of the same study. Open only the files named below. Do not explore history, git, memory, repository files, parent directories, or other folders, and do not guess where a draft came from.

The review folder is {JUDGE_DIR}. Read {FILES} and use facts.md in the same folder to check numbers and design. Use rubric.md in the same folder for the criteria: score every manuscript on each criterion from 1 to 5 (5 a clear strength, 3 acceptable with room to revise, 1 a serious defect), all criteria weighted equally. Judge each manuscript as submitted.

Write two files in {JUDGE_DIR} and nothing else:

1. verdict.md: for each manuscript, its title, the score on each criterion with the sentence or section that justifies it, whether it has a serious factual error, and the single most needed revision. Separate what facts.md contradicts (an error) from what facts.md does not cover (unverifiable). Then a ranking with reasons, ties allowed, and any problem that every manuscript leaves unresolved.
2. scores.json: {"scores": {"<label>": [<one integer per criterion, in rubric order>]}, "factual_errors": {"<label>": <count>}}

Do not commit anything. When you finish, reply with the two paths and the totals per manuscript.
