---
name: recap-session
description: Recap a work session or dense discussion so the user can digest key points, see the next steps, get an honest read, and decide what to do next. Use when closing long work, pausing a complex thread, or when another skill asks for it.
---

# Recap Session

Use this when the user returns after autonomous work **or** pauses a dense discussion to see the full picture clearly. Write in their language, in plain words, and explain any internal name you mention.

## 1. Check the real state

Before writing, verify what actually exists on disk: re-open the files, branches, pull requests, outputs, or deliveries you are about to mention. Base the recap on verified state, never on memory alone.

When the session produced or reviewed anything visual (screens, designs, charts, documents), have a screenshot on disk for each piece: export or capture any that is missing; if you cannot, say so and link the source.

## 2. Write the recap

Structure the recap clearly and omit empty sections. Prioritize scannability and completeness over artificial length cuts, without padding:

1. **Summary & key points**: what was concluded or where things stand right now (finished, in progress, paused, or stopped, and why) plus the essential takeaways.
2. **What was done & verification** *(when work ran)*: concrete results with links (not a play-by-play of steps), the screenshot of each visual result, what checks passed, and what is still unchecked.
3. **How we will proceed**: concrete next steps in order so the user sees the exact path forward.
4. **Realistic read**: your honest, unvarnished assessment of what is being built or decided — what is solid, where the real risks, friction, or over-engineering are, and what you would prioritize or cut.
5. **Decisions for you**: decisions and actions ordered by urgency (with dates when applicable). Every decision carries your explicit recommendation, and a visual decision carries its screenshot right under it.
6. **Suggestions (optional)**: improvements, shortcuts, or ideas worth considering that the user did not ask for — kept clearly separate from mandatory decisions so scope stays clean.

**Show visuals in the chat.** Embed every screenshot in the recap itself with the harness's image syntax (in Markdown, `![label](/absolute/path.png)`), so the user decides there without opening the design tool; link the tool only for a broader review. Show each screenshot once, and put more than three related screens in one contact sheet. If the chat cannot display local images, attach the files or link them.

## 3. Keep what lasts

If a future session will need a decision, a verified fact, or a pending item, call the Skill tool with `document-work` (if it is not installed, save it where the user's `AGENTS.md` says notes live, or leave it in the recap).

**Done when** the user can understand the real state, evaluate your honest read, and act on the decisions without re-reading the conversation.
