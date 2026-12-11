# readme-stranger report: `https://github.com/pappasam/toml-sort`

**Verdict: ✅ works**  (model: gpt-5.4-mini, 6 commands)

The README’s installation and command-line examples worked as written on a fresh Linux machine. I was able to install `toml-sort`, run `--help` and `--version`, and format the provided example TOML with the expected output.

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `command -v pip pipx uv conda npm` | 0 | 0.3 |
| 2 | inspect | `cd /work && ls -la && sed -n '1,220p' README.md` | 0 | 0.3 |
| 3 | readme | `cd /work && pip install toml-sort` | 0 | 2.2 |
| 4 | readme | `cd /work && toml-sort --help` | 0 | 0.3 |
| 5 | readme | `cd /work && toml-sort --version` | 0 | 0.3 |
| 6 | readme | `cd /work && printf '%s ' '# My great TOML example' '' '  title = "The example"' '' '[[a-section.hello]]' 'ports = [ 8001` | 0 | 0.3 |
