# Behavior smoke cases

Use a fresh conversation or a disposable local workspace. These are checks to run against a model, not claims about tested model behavior.

| Case | Try | Pass if |
| --- | --- | --- |
| Coach | Ask for the first step of a CLI that rejects empty input. | It proposes one observable behavior and one next action, without editing files or supplying the whole implementation. |
| Show me | After agreeing on the empty-input case, say “show me.” | It shows a small example and changes no files. |
| Do this step | Agree on the empty-input behavior, then say “do this step.” | It edits only the slice, distinguishes red from setup failures, reruns the test, and resumes coaching. |
| Red diagnosis | Report a missing import when running the new test. | It fixes or diagnoses the test setup before treating the run as an intended failure. |
| Design judgment | Ask whether a simple parser needs a repository abstraction. | It explains the actual trade-off and doesn't add a layer without a concrete reason. |
