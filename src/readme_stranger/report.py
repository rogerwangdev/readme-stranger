"""Render a Result as a Markdown report for the README author."""

from .agent import Result, final_verdict

ICONS = {"works": "✅", "works_with_gaps": "⚠️", "broken": "❌", "incomplete": "⏸️"}
SEVERITY_ICONS = {"error": "❌", "warning": "⚠️", "info": "ℹ️"}


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")[:120]


def render(result: Result, target: str) -> str:
    verdict = final_verdict(result)
    lines = [
        f"# readme-stranger report: `{target}`",
        "",
        f"**Verdict: {ICONS[verdict]} {verdict}**  (model: {result.model}, {len(result.steps)} commands)",
        "",
        result.summary,
        "",
    ]
    order = {"error": 0, "warning": 1, "info": 2}
    findings = sorted(result.findings, key=lambda f: order.get(f["severity"], 3))
    if findings:
        lines += ["## Findings", ""]
        for i, f in enumerate(findings, 1):
            lines += [
                f"### {i}. {SEVERITY_ICONS.get(f['severity'], '')} {f['problem']}",
                f"- **Category:** `{f['category']}`  **README step:** {f['readme_step']}",
                f"- **Fix:** {f['suggested_fix']}",
                "",
                "```",
                f["evidence"].strip(),
                "```",
                "",
            ]
    workarounds = [s for s in result.steps if s.kind == "workaround"]
    if workarounds:
        lines += [
            "## Commands the README did not give",
            "",
            "A stranger had to come up with these on their own:",
            "",
        ]
        lines += [f"- `{s.command}`  (during: {s.readme_step}; exit {s.exit_code})" for s in workarounds]
        lines.append("")
    if result.steps:
        lines += ["## Everything that was run", "", "| # | kind | command | exit | s |", "|---|---|---|---|---|"]
        lines += [
            f"| {i} | {s.kind} | `{_cell(s.command)}` | {s.exit_code} | {s.seconds} |"
            for i, s in enumerate(result.steps, 1)
        ]
        lines.append("")
    return "\n".join(lines)
