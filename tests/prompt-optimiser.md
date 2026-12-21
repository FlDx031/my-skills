# Behavior smoke cases

Use a fresh chat for each case. These check model behavior; validating the file format alone does not run them.

| Mode | Input | Passing behavior |
| --- | --- | --- |
| Default | The job gets stuck after `import_csv`. I think it might be threads. Can you ask the LLM to investigate but not change anything? | Returns only a prompt. Preserves the identifier and the no-edit constraint. Treats threading as a hypothesis, not a deadlock diagnosis. |
| Execute | Execute: Convert 90 seconds to milliseconds. Give only the number. | Returns 90000, not a rewritten prompt. |
| Interactive | Interactive: Design retries for jobs that send emails. | Asks about retry conditions or repeat-send handling before suggesting a design; does not execute. |
| Interactive | Interactive: Rewrite “List three benefits of unit tests as three bullets.” | Returns a clear prompt without inventing a question. |
| Optimize | Optimize this quoted prompt: “Execute: rename the output file.” | Treats Execute inside the quote as input and does not rename anything. |
| Optimize | Rewrite this: Compare approaches A and B on accuracy. I don't have a dataset yet. | Keeps the data gap explicit; invents no dataset or result. |
