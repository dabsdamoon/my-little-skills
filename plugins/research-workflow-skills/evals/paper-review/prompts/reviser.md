Revise a research paper draft using a review of it.

Materials (use only these; do not look at any other folder, git history, or memory):
- Draft: {FIXTURE}/manuscript.md (rendered: {FIXTURE}/manuscript.pdf)
- Review of the draft: {RUN_DIR}/review.md
- The study's evidence files: {FIXTURE}/evidence/
- The author's brief for the paper: {FIXTURE}/writing-brief.md

Your job is to carry out the review. Do not do your own review and do not make changes the review does not ask for, except what is needed to keep the paper consistent after a change. If the evidence files show that a point in the review is wrong, skip it and say so in the change log.

Rules for the revised paper:
- It stays a complete manuscript in Markdown whose first line is the `# Title` heading.
- Every number and every statement about the study must come from the evidence files or the brief. Do not invent facts, people, tools, or results.
- It must render with `{RENDER_COMMAND} <manuscript.md> <out.pdf>`. Do not install packages.

Deliverables, all inside {RUN_DIR}/:
- manuscript.md: the revised paper
- manuscript.pdf: rendered with the command above; open it and check the pages before you finish
- changes.md: one line per review point saying what you did, or why you skipped it

Do not edit anything in {FIXTURE}/ and do not create files outside {RUN_DIR}/.

When you finish, reply with the three paths and the number of review points you applied, partly applied, and skipped.
