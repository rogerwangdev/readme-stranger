# Launch and feedback

## Where it was announced

| Date | Where | Link |
|---|---|---|
| 2026-12-11 | `#general` in "nlp+gaming", a small private Discord server of friends who write code | [message](https://discord.com/channels/1433999966870704141/1433999967575343169/1580819721085788262) |

The server is private, so the message link only opens for members. An invite link is available
on request. This is the post (screenshot cropped to the message, so other members' names are not
shown):

![The announcement in the Discord channel, dated December 11, 2026](docs/launch-discord.png)

The post said what the tool does, how to install it (`pipx install readme-stranger`), what a run
costs, and asked people to run it on one of their own repos and report what it got right or wrong.

## Where to get it

- PyPI: <https://pypi.org/project/readme-stranger/>
- Source: <https://github.com/rogerwangdev/readme-stranger>

## Feedback received

None yet.

When feedback arrives it will be listed here with what changed because of it. Until then, the
changes between versions came from our own testing, which is recorded in [TESTING.md](TESTING.md):

| Version | What changed | Why | Result |
|---|---|---|---|
| 0.1.0 | First release | | 5 of 22 findings on real repos were false alarms |
| 0.1.1 (current) | Two prompt rules and a review step for findings | To cut those false alarms | 1 of 9 findings was a false alarm; the 5 earlier ones did not come back |

0.1.1 is the latest release on PyPI, and the code on `main` is the same as that release.
