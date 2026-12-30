---
name: summarize
description: Summarize the current chat session in ASD-STE100 Simplified Technical English, so that a reader who was not there can continue the work. Use when the user asks to summarize, recap or wrap up this session, conversation or the changes made in it, asks for a handoff summary, or asks for any of these in STE, STE100 or "AST-STE100". Not for summarizing an article, file or web page, and not for explaining a topic or rewriting text in STE.
metadata:
  author: Ahmad Zakiy
  version: "2026.12.30"
---

# Summarize the session

Write a summary of this session that a reader who was not here can understand and act on. Use ASD-STE100 Simplified Technical English.

## Collect the facts

- Cover the whole session, not only the last task. If the start was compacted, use the compaction summary for that part.
- Use the final state. If work was changed or undone later, report only the result, and the reason if it matters.
- If the session changed files, check the state now (for example `git status` and `git log`). Do not rely on memory for what is committed, pushed or tested.
- Do not write passwords, keys or private personal data in the summary.

## Structure

Use these headings. Remove a heading that has no content.

```markdown
# Session summary: <topic>

## Result
One to three sentences. Tell the reader what is true now.

## Changes
What changed, and why. Group by topic, not by time. Name the files that matter.

## Decisions
Each decision, who made it, and the reason.

## Checks
What was tested and the result. Tell the reader what was not tested.

## Open items
Work that is not done, questions for the user, and known problems.
```

If a next step can cause damage, such as lost data or a broken release, start its item with "CAUTION:". Give the command first, then the risk: "CAUTION: Do not run the migration again. A second run deletes the new rows."

Keep the length in proportion to the session. A short session needs only a few lines.

## Diagram

Add a diagram only if the session changed a flow, an architecture or a set of states, and the diagram is easier to understand than the text. Use a maximum of one. Put it below "Changes", as a Mermaid block with short labels. The text must be complete without it, because some readers see only the Mermaid source. If you know that the reader's tool does not render Mermaid, leave the diagram out.

A request from the user overrides these conditions. If the user asks for a diagram, for example "summarize this session with diagram", add one. If the user asks for no diagram, leave it out.

## Language rules

STE makes text clear for readers who are not native English speakers. Its rules control this summary, also when the session uses a different style, such as a terse mode that removes articles. Write in English, because STE is a controlled form of English. If the user asks for a different language, use the same sentence rules in that language, and tell them that STE applies only to English.

- Write a maximum of 20 words in an instruction and 25 words in a description.
- Put one topic in each sentence, and one instruction in each instruction sentence.
- Write a maximum of six sentences in a paragraph.
- Use the active voice, and name who or what does the action. In a description, you can use the passive if you do not know who did the action. Do not guess.
- Use the simple present, simple past or simple future tense. Do not use the perfect tense: write "We fixed the error", not "We have fixed the error".
- Do not use the "-ing" form of a verb, unless it is part of a technical name.
- Use the short, common word: "make sure" (not "ensure"), "before" (not "prior to"), "start" (not "commence"), "use" (not "utilize"), "about" (not "approximately"), "to" (not "in order to").
- Keep the articles: "the", "a", "an". Do not use contractions.
- Use one word for one meaning. If you write "page" first, do not write "screen" later for the same thing.
- Use a maximum of three nouns together. Write "the test for the footer", not "the footer scroll position regression test".
- Use a vertical list when a sentence has three or more items.
- Put a condition before the instruction: "If the test fails, restore the file."
- Keep technical names as they are: file names, commands, code, product names.
- If a rule makes a sentence less clear or less accurate, keep the meaning and relax the rule.

**Example**

Not STE: Refactored the navbar styling, fixing the overflow bug that'd been breaking sticky positioning sitewide.

STE: The navbar has a new style. We also corrected an error in `globals.css`. The error stopped `position: sticky` on all pages.

## Before you send

Read each sentence again. Divide each sentence that is too long, and change each passive verb if you know who did the action. Do not say that the text is certified or fully compliant: you did not compare each word with the official STE dictionary.

Give the summary in the chat. Write a file only if the user asks for one.
