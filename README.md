# My Skills

A personal collection of project-local agent skills.

| Skill | What it does | Try |
| --- | --- | --- |
| [Prompt Optimiser](.agents/skills/prompt-optimiser/SKILL.md) | Turns natural requests into precise prompts. Supports Optimize, Execute, and Interactive. | `$prompt-optimiser Optimize: Rewrite my debugging request.` |
| [Help Me Code](.agents/skills/help-me-code/SKILL.md) | Coaches you through building software in small, test-driven steps. You drive by default. | `$help-me-code Help me build a CSV CLI. I want to write the code.` |
| [Devil’s Advocate](.agents/skills/devils-advocate/SKILL.md) | Stress-tests a hypothesis, decision, or conclusion and suggests what would settle it. | `$devils-advocate Challenge the case for building before testing demand.` |
| [Socratic Tutor](.agents/skills/socratic-tutor/SKILL.md) | Teaches through diagnostic questions, a mastery map, spaced review, and a final assessment. | `$socratic-tutor Teach me stochastic calculus.` |

Socratic Tutor is imported unchanged from [Jane Street's agent skills](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor) under its [MIT license](.agents/skills/socratic-tutor/LICENSE.md).

## Use a skill

Open this repository as a workspace, or copy a skill's entire folder into another project's `.agents/skills/` directory. Then invoke it by name. The skills are Markdown and have no runtime dependencies or supporting scripts.

## Verify the collection

Run `python3 -m unittest discover -s tests -v` (standard library only). For live behavior, see the sample checks in [tests/](tests/). The automated tests cover packaging and skill metadata, not model behavior.
