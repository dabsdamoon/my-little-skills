---
name: procedure-checklist
description: Use when the user wants to save an agreed sequence of work as a Markdown checklist for later use, resume a saved procedure, or record progress and result links in an existing procedure checklist.
license: MIT
---

# Procedure Checklist

Save the agreed procedure as a Markdown checklist someone can resume without rereading the conversation. Execute the steps when the user has authorized execution.

1. Locate the document in the **target project's repository**. Use the path the user supplies or update the existing checklist for the same procedure. For a new file without a supplied path, use `docs/procedures/<descriptive-kebab-case-name>.md` in that repository.
2. Preserve the agreed step numbers, order, and distinct outcomes. Start with a descriptive title and give each step one Markdown task checkbox. Put agreed numbers in the item text so numbering gaps remain visible when rendered. Use a single line for straightforward steps.
3. When a step involves an experiment, a handoff, or several actions, or the user asks for more detail, add indented bullets for what to use and do, how to tell it is complete, and what result to save. Include known inputs, dependencies, commands, and result paths when they matter to resuming the work. Keep each detail with its step. Mark unresolved choices where they affect execution.
4. On update, read the existing file and edit the affected steps in place. Carry forward completed checkboxes and verified result links for the same steps, including steps the current request does not mention. Change a completed state or replace a verified link when the user corrects it or confirms a revised step or result. Leave new, in-progress, and unverified work unchecked. Check a step when its completion is confirmed by the user or supported by evidence. Attach the confirmed result to the corresponding step as a Markdown link, using paths relative to the checklist for repository files.
5. After saving, identify the first unchecked step in document order near the top and in the reply. Refresh that line on every update, and state that all steps are complete if none are unchecked. Return the saved file path.

Example after recording a completed review:

```markdown
# Release notes review

**Next:** Step 3. Confirm the release date.

- [x] **1. Review the draft.** [Reviewed draft](../releases/reviewed-draft.md)
- [ ] **3. Confirm the release date.**
  - Compare the proposed date in the draft with the release calendar.
  - Mark complete when the release owner confirms the date. Add the schedule link to this item.
```
