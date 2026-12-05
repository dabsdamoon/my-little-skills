---
name: procedure-checklist
description: Use when the user wants to save an agreed sequence of work as a Markdown checklist for later use, resume a saved procedure, or record progress and result links in an existing procedure checklist.
license: MIT
---

# Procedure Checklist

Save the agreed procedure as a short Markdown document someone can pick up later. Writing or updating the checklist records work; it does not authorize executing the steps.

1. Locate the document in the **target project's repository**. Use the path the user supplies or update the existing checklist for the same procedure. For a new file without a supplied path, use `docs/procedures/<descriptive-kebab-case-name>.md` in that repository.
2. Preserve the agreed step numbers, order, and distinct outcomes. Start with a descriptive title and give each step one Markdown task checkbox. Put agreed numbers in the item text so numbering gaps remain visible when rendered. Add brief details only where needed to carry out or verify a step.
3. On update, read the existing file and edit the affected steps in place. Carry forward completed checkboxes and verified result links for the same steps, including steps the current request does not mention. Change a completed state or replace a verified link when the user corrects it or confirms a revised step or result. Leave new, in-progress, and unverified work unchecked. Check a step when its completion is confirmed by the user or supported by evidence. Attach the confirmed result to the corresponding step as a Markdown link, using paths relative to the checklist for repository files.
4. After saving, identify the first unchecked step in document order near the top and in the reply. Refresh that line on every update, and state that all steps are complete if none are unchecked. Return the saved file path.

Example after recording a completed review:

```markdown
# Release notes review

**Next:** Step 3. Confirm the release date.

- [x] **1. Review the draft.** [Reviewed draft](../releases/reviewed-draft.md)
- [ ] **3. Confirm the release date.**
```
