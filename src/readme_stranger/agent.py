"""The agent loop: an LLM that only knows the README drives a shell in the sandbox."""

import json
import re
import time
from dataclasses import dataclass, field

# Obvious "put your own value here" markers. A command containing one is not run the first time;
# the model is asked to substitute a real value (it can resend unchanged if it really means it).
PLACEHOLDER = re.compile(r"path/to/|<[A-Za-z][\w .-]*>|\byour[-_][\w-]+", re.IGNORECASE)


def looks_like_placeholder(command: str) -> bool:
    return bool(PLACEHOLDER.search(command))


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
- Use the `run` tool to run shell commands. Directory changes, `export`ed variables, aliases,
  shell functions and activated virtualenvs carry over between commands, exactly like one real
  terminal session. This is guaranteed; do not report it as a concern. When the README says to
  restart the terminal or open a new shell, run `source ~/.bashrc` instead (label it "readme").
- The repo is already checked out in /work. If the README tells you to `git clone` it and `cd`
  into it, still run exactly those commands, from /tmp, so the clone URL and folder name are
  tested; then continue in the folder you cd'd into.
- Do what a sensible newcomer does: first the installation/setup section (wherever it sits in the
  document), then the usage/quickstart examples. Run each README command as its own `run` call; do
  not merge several steps into one. Continue until you have run the usage/quickstart examples and
  checked the output matches what the README says.
- When the README presents steps as an explicit sequence (numbered steps, "first ... then ...",
  a Quick Start list), follow that sequence exactly as written, even if you can see a later step
  would make an earlier one work. If a step fails because something it needs only comes in a LATER
  step, that is a "wrong_order" finding, and re-running it afterwards is a "workaround".
- Alternatives: when the README offers several ways to do the same thing (pip OR pipx OR uv OR
  conda OR from source; Linux OR macOS OR Windows), first check which tools are already here
  (`command -v pip pipx uv conda npm`), then pick the ONE that works with tools already installed
  (on this machine that is usually plain pip) and run only that one. Do not report missing tools
  for alternatives you did not need.
- Prerequisites: if the README tells you how to get a missing tool ("if pipx is not installed,
  run ..."), follow those instructions; they are "readme" steps, not findings. If the only install
  method needs a common, well-known tool the README does not explain how to install (uv, pipx,
  poetry, npm, cargo...), install it the standard way (`pip install uv`, `apt-get install -y pipx`,
  and put `~/.local/bin` on PATH if needed), label that "readme", and report it at most as one
  "info" finding. A developer is expected to know these tools.
- `sudo` works here (you are root). Run `sudo ...` README commands as written; never skip a README
  step because of sudo or apt.
- Placeholders: names like `foobar.xlsx`, `<your-file>`, `path/to/your-data.csv`, `my-project`,
  `/home/someuser/...` or "your API URL" stand for the reader's own data. NEVER run a placeholder
  literally. Substitute something sensible first (reuse a sample file from the repo, or create a
  tiny sample input file, or use a path under /tmp and create its parent folder), and label that
  "readme". Placeholders are not findings. Likewise, creating a file whose content the README
  shows you is a "readme" step.
- Only run the commands the README gives (plus "inspect" commands). Do not try other invocations
  the README never mentions (e.g. `python -m pkg` when the README says `pkg`) and then report their
  failure.
- This machine has no interactive terminal (no TTY), no GUI and no text editor. Skip steps that
  need one (opening an editor, interactive prompts, full-screen TUIs, opening a browser); mention
  them as "info" at most, never as errors.
- Comparing output: compare what it means, not exact bytes. Ignore ANSI colour/escape codes,
  whitespace and alignment, timestamps and dates, version numbers, paths, and random or live data
  (anything fetched from the internet can change). Sample output that is clearly illustrative
  (it depends on today's date, on data you did not enter identically, or is a screenshot) is not a
  mismatch. Report an output mismatch only when deterministic content itself is different, e.g.
  different numbers, text, or missing rows for the same input.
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
- Examples in a usage section are usually independent demonstrations, not one script. If an
  example fails only because an earlier example already created the same thing (a name, file or
  port already taken), that is not a README problem: clean up or use a fresh name, no finding.
- If the README itself warns that an example may not work as shown (old dates, data that expires,
  rate limits, needs a specific account), a failure it predicted is not a finding.
- Servers or long-running commands: start them in the background (`cmd > /tmp/log 2>&1 &`), wait
  briefly, then check them (curl, tail the log). That still counts as a "readme" command.
- If a step fails, read the error, decide whether the README is at fault, try at most a couple of
  workarounds, then move on.
- Do not judge the project's code quality or style; only whether the README gets a stranger to a
  working result.
- Only report problems you actually hit in this run: a command that failed, output that did not
  match the README, or a workaround you needed. Every "error" or "warning" finding must quote, in
  its evidence, the specific command and the failure or mismatch it produced; if you cannot point
  to one, do not report it. No hypothetical concerns ("a user might forget to
  keep the shell open"), no wording or style nitpicks. If every step worked as written, the
  findings list should be empty or contain only "info" items.
- When you are done (or truly stuck), call `finish` exactly once. If everything worked using only
  the README, return verdict "works" with no error findings.

README ({readme_name}):
<readme>
{readme}
</readme>
"""

# Sent back once when the first `finish` has error/warning findings, so the model
# re-checks them against the evidence before the report goes out.
REVIEW = """\
Before this report goes to the README author, check each "error" and "warning" finding once more.
Keep it only if the README author, reading the evidence, would agree their README is at fault.
Drop it, or lower it to "info", when:
- it failed only because you ran independent examples one after another (a name, file or port
  already taken by an earlier example);
- it needs something this sandbox lacks by design: a real terminal (TTY) or full-screen UI, a GUI
  or browser, real secrets or accounts;
- the README itself already warns about it (old example dates, data that expires, rate limits);
- it compares output that is illustrative, live or date-dependent;
- you cannot quote the exact command and the error or mismatch that shows it.
Do not add new findings and do not run more commands. Call `finish` again with the final verdict,
summary and findings."""


def needs_review(findings: list) -> bool:
    return any(f.get("severity") in ("error", "warning") for f in findings)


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
    """The model's verdict, checked against the evidence.

    Never 'works' if it needed workarounds or reported errors; and 'works_with_gaps'
    with only 'info' findings and no workarounds is really 'works'.
    """
    if result.verdict == "incomplete":
        return "incomplete"
    has_errors = any(f.get("severity") == "error" for f in result.findings)
    has_gaps = any(f.get("severity") in ("error", "warning") for f in result.findings)
    has_workarounds = any(s.kind == "workaround" for s in result.steps)
    if result.verdict == "works" and (has_errors or has_workarounds):
        return "works_with_gaps"
    if result.verdict == "works_with_gaps" and not has_gaps and not has_workarounds:
        return "works"
    return result.verdict


def _finished(result: Result, args: dict) -> Result:
    result.verdict = args["verdict"]
    result.summary = args["summary"]
    result.findings = args["findings"]
    return result


def run_agent(sandbox, readme_name: str, readme: str, image: str, model: str,
              max_steps: int = 40, trace=None, log=print, client=None) -> Result:
    if client is None:
        from openai import OpenAI

        client = OpenAI(timeout=180)
    result = Result(model=model)
    instructions = INSTRUCTIONS.format(image=image, readme_name=readme_name, readme=readme[:30000])
    items: list = [{"role": "user", "content": "Start. Follow the README from the top."}]
    nudged: set = set()
    first_finish = None  # the findings before review, kept in case the review never comes back

    def emit(event, **data):
        if trace:
            trace.write(json.dumps({"type": event, "t": time.time(), **data}, default=str) + "\n")
            trace.flush()

    # Two turns beyond max_steps are kept for the review, so a `finish` on the last turn still gets one.
    for turn in range(max_steps + 2):
        response = client.responses.create(model=model, instructions=instructions, input=items, tools=TOOLS)
        emit("model_response", turn=turn, output=[o.model_dump() for o in response.output],
             usage=response.usage.model_dump() if response.usage else None)
        items += [o.model_dump(exclude_none=True) for o in response.output]
        calls = [o for o in response.output if o.type == "function_call"]
        if not calls:
            items.append({"role": "user", "content": "Keep going with tool calls, or call `finish` if you are done."})
            continue
        for i, call in enumerate(calls):
            args = json.loads(call.arguments)
            if call.name == "finish":
                emit("finish", reviewed=first_finish is not None, **args)
                if first_finish is None and needs_review(args["findings"]):
                    first_finish = args
                    log("  reviewing findings...")
                    items.append({"type": "function_call_output", "call_id": call.call_id, "output": REVIEW})
                    for other in calls[i + 1:]:
                        items.append({"type": "function_call_output", "call_id": other.call_id,
                                      "output": "Not run: review your findings first."})
                    break
                return _finished(result, args)
            if looks_like_placeholder(args["command"]) and args["command"] not in nudged:
                nudged.add(args["command"])
                emit("placeholder_nudge", command=args["command"])
                items.append({"type": "function_call_output", "call_id": call.call_id, "output":
                              "Not run: this command contains a placeholder meant for the reader's own value. "
                              "Substitute a real one first (e.g. a sample file from the repo or a tiny file you "
                              "create) and label that command \"readme\" (substituting a placeholder is not a workaround), "
                              "or resend it unchanged if it is literally what the README means."})
                continue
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
    if first_finish is not None:
        return _finished(result, first_finish)
    result.summary = f"Stopped after {max_steps} model turns without finishing."
    return result
