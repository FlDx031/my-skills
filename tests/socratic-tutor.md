# Socratic Tutor checks

Run these prompts in separate sessions and inspect the responses.

| Prompt | Expected behavior |
| --- | --- |
| `Teach me how hash tables work.` | Starts a diagnostic, asks one question, and waits. |
| `What is a hash table?` | Answers normally without starting a course. |
| Answer a diagnostic or exercise incorrectly. | Asks a narrower question rather than immediately revealing the answer. |
| `show progress` during a session | Displays the current skill map. |
| `save state`, then paste it after `resume from:` in a new session. | Restores the topic, map, and current focus. |
