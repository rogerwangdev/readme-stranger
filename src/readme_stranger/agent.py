"""The agent loop: an LLM that only knows the README drives a shell in the sandbox."""

import json
import os
import time
from dataclasses import dataclass, field

CATEGORIES = [
    "missing_step", "missing_dependency", "missing_env_var", "missing_system_tool",
    "wrong_command", "wrong_order", "version_requirement", "needs_secret", "other",
]

INSTRUCTIONS = """\
You are a stranger trying to use a software project for the first time. You know NOTHING about it
except its README, which is given below. You have a fresh Linux machine ({image}) with the repo
checked out in /work. Your job: follow the README literally, as a newcomer would, and find every
place where the README is wrong or incomplete.

How to work:
- Use the `run` tool to run shell commands. Directory changes and exported variables carry over
  between commands, like a real terminal.
- Go through the README's instructions strictly in the order they appear in the document, top to
  bottom, the way a newcomer reads it, even if you can see a later section would make an earlier
  one work. Run each README command as its own `run` call; do not merge several steps into one.
  Continue until you have run the usage/quickstart examples and checked the output matches what
  the README says.
- If a step fails because something it needs only appears LATER in the README, that is a
  "wrong_order" finding. Re-running the step after the later section is a "workaround".
- Label every command with `kind`:
  * "readme": a command the README tells you to run (placeholders filled in sensibly is fine).
  * "inspect": read-only looking around (ls, cat, python --version, reading an error). Free.
  * "workaround": ANYTHING else that changes the machine: installing something the README did not
    mention, renaming a command, reordering steps, creating a file. Workarounds are allowed so you
    can keep going, but each one means the README has a gap, and you MUST report it as a finding.
- Do not "fix" problems silently. If you needed knowledge the README did not give you, that is a finding.
- Secrets: you have no real API keys or passwords. If the README tells you to set one, set an
  obviously fake value and continue as far as possible; report it with category "needs_secret" and
  severity "info". If the program needs a variable the README never mentions, that is
  "missing_env_var" with severity "error".
- Servers or long-running commands: start them in the background (`cmd > /tmp/log 2>&1 &`), wait
  briefly, then check them (curl, tail the log). That still counts as a "readme" command.
- If a step fails, read the error, decide whether the README is at fault, try at most a couple of
  workarounds, then move on.
- Do not judge the project's code quality or style; only whether the README gets a stranger to a
  working result.
- Only report problems you actually hit in this run: a command that failed, output that did not
  match the README, or a workaround you needed. No hypothetical concerns ("a user might forget to
  keep the shell open"), no wording or style nitpicks. If every step worked as written, the
  findings list should be empty or contain only "info" items.
- When you are done (or truly stuck), call `finish` exactly once. If everything worked using only
  the README, return verdict "works" with no error findings.

README ({readme_name}):
<readme>
{readme}
</readme>
"""

TOOLS = [
    {
        "type": "function",
        "name": "run",
        "description": "Run one shell command (bash) in the sandbox and get its exit code and output.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string"},
                "kind": {"type": "string", "enum": ["readme", "inspect", "workaround"]},
                "readme_step": {"type": "string", "description": "Which README step/section this is for, quoted briefly."},
                "timeout_seconds": {"type": "integer", "description": "Max seconds, 10-600. Use 600 for big installs."},
            },
            "required": ["command", "kind", "readme_step", "timeout_seconds"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "finish",
        "description": "End the run with your verdict and findings.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "verdict": {"type": "string", "enum": ["works", "works_with_gaps", "broken"]},
                "summary": {"type": "string", "description": "Two or three sentences for the README author."},
                "findings": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "severity": {"type": "string", "enum": ["error", "warning", "info"]},
                            "category": {"type": "string", "enum": CATEGORIES},
                            "readme_step": {"type": "string"},
                            "problem": {"type": "string"},
                            "evidence": {"type": "string", "description": "The command and the key error line(s)."},
                            "suggested_fix": {"type": "string", "description": "Concrete README change."},
                        },
                        "required": ["severity", "category", "readme_step", "problem", "evidence", "suggested_fix"],
                        "additionalProperties": False,
                    },
                },
            },
            "required": ["verdict", "summary", "findings"],
            "additionalProperties": False,
        },
    },
]


@dataclass
class Step:
    command: str
    kind: str
    readme_step: str
    exit_code: int
    seconds: float


@dataclass
class Result:
    verdict: str = "incomplete"
    summary: str = ""
    findings: list = field(default_factory=list)
    steps: list = field(default_factory=list)
    model: str = ""


def final_verdict(result: Result) -> str:
    """The model's verdict, but never 'works' if it needed workarounds or reported errors."""
    if result.verdict == "incomplete":
        return "incomplete"
    has_errors = any(f.get("severity") == "error" for f in result.findings)
    has_workarounds = any(s.kind == "workaround" for s in result.steps)
    if result.verdict == "works" and (has_errors or has_workarounds):
        return "works_with_gaps"
    return result.verdict


def run_agent(sandbox, readme_name: str, readme: str, image: str, model: str,
              max_steps: int = 40, trace=None, log=print) -> Result:
    from openai import OpenAI

    client = OpenAI(timeout=180)
    result = Result(model=model)
    instructions = INSTRUCTIONS.format(image=image, readme_name=readme_name, readme=readme[:30000])
    items: list = [{"role": "user", "content": "Start. Follow the README from the top."}]

    def emit(event, **data):
        if trace:
            trace.write(json.dumps({"type": event, "t": time.time(), **data}, default=str) + "\n")
            trace.flush()

    for turn in range(max_steps):
        response = client.responses.create(model=model, instructions=instructions, input=items, tools=TOOLS)
        emit("model_response", turn=turn, output=[o.model_dump() for o in response.output],
             usage=response.usage.model_dump() if response.usage else None)
        items += [o.model_dump(exclude_none=True) for o in response.output]
        calls = [o for o in response.output if o.type == "function_call"]
        if not calls:
            items.append({"role": "user", "content": "Keep going with tool calls, or call `finish` if you are done."})
            continue
        for call in calls:
            args = json.loads(call.arguments)
            if call.name == "finish":
                result.verdict = args["verdict"]
                result.summary = args["summary"]
                result.findings = args["findings"]
                emit("finish", **args)
                return result
            timeout = max(10, min(600, int(args.get("timeout_seconds") or 120)))
            log(f"  [{args['kind']:<10}] $ {args['command']}")
            started = time.time()
            code, output = sandbox.run(args["command"], timeout=timeout)
            step = Step(args["command"], args["kind"], args["readme_step"], code, round(time.time() - started, 1))
            result.steps.append(step)
            emit("run", **step.__dict__, output=output)
            items.append({
                "type": "function_call_output", "call_id": call.call_id,
                "output": f"exit code: {code}\n{output}",
            })
        if turn == max_steps - 2:
            items.append({"role": "user", "content": "You are almost out of steps. Call `finish` now."})
    result.summary = f"Stopped after {max_steps} model turns without finishing."
    return result
