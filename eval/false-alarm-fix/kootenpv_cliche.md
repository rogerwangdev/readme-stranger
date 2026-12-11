# readme-stranger report: `https://github.com/kootenpv/cliche`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 35 commands)

The main install flow and quickstart worked: `pip install cliche`, `cliche install mytool`, generated commands, help, `--llm-help`, `cliche ls`, uninstall, and meta commands all ran successfully. The only gap I hit was in the Pydantic example: following that section literally failed until I installed Pydantic myself.

## Findings

### 1. ⚠️ The README's Pydantic example uses `from pydantic import BaseModel` and shows `mytool serve` working with flattened model fields, but the setup instructions only install `cliche`; Pydantic is not installed as part of that. Without Pydantic present, the example did not behave as documented and treated `cfg` as a required positional argument.
- **Category:** `missing_dependency`  **README step:** Examples by feature: Pydantic models as parameters
- **Fix:** Before the Pydantic example, state that Pydantic must be installed separately, e.g. `pip install pydantic`, or provide/install a documented extra such as `pip install 'cliche[pydantic]'` if supported.

```
Command: `mytool serve`
Key output:
```
usage: mytool serve ... cfg
POSITIONAL ARGUMENTS:
  cfg               |Config|
the following arguments are required: cfg
```
Inspection confirmed the dependency was absent:
```
python - <<'PY'
import pydantic; print(pydantic.__version__)
PY
ModuleNotFoundError: No module named 'pydantic'
```
After workaround `pip install pydantic`, rerunning `mytool serve` produced the documented output: `localhost:8080 tls=False`.
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `pip install pydantic`  (during: Examples by feature: Pydantic models require pydantic; exit 0)
- `mytool serve`  (during: Examples by feature: rerun mytool serve after installing pydantic; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la` | 0 | 0.2 |
| 2 | inspect | `command -v pip pipx uv conda npm \|\| true` | 0 | 0.3 |
| 3 | readme | `pip install cliche` | 0 | 3.5 |
| 4 | readme | `mkdir my_tool && cd my_tool` | 0 | 0.2 |
| 5 | readme | `cat > ops.py <<'EOF' from cliche import cli  @cli def greet(name: str, loud: bool = False):     """Say hi to someone.   ` | 0 | 0.3 |
| 6 | readme | `cliche install mytool` | 0 | 2.7 |
| 7 | readme | `mytool greet world` | 0 | 0.3 |
| 8 | readme | `mytool greet world --loud` | 0 | 0.4 |
| 9 | readme | `mytool --help` | 0 | 0.3 |
| 10 | readme | `mytool --llm-help` | 0 | 0.3 |
| 11 | readme | `cat > calc.py <<'EOF' from cliche import cli  @cli def add(a: int, b: int):     print(a + b) EOF` | 0 | 0.3 |
| 12 | readme | `cliche install calc` | 0 | 2.5 |
| 13 | readme | `calc add 2 3` | 0 | 0.4 |
| 14 | readme | `cat >> ops.py <<'EOF'  @cli("math") def add(a: int, b: int): print(a + b)  @cli("math") def mul(a: int, b: int): print(a` | 0 | 0.3 |
| 15 | readme | `mytool math add 2 3` | 0 | 0.4 |
| 16 | readme | `mytool text upper hello` | 0 | 0.4 |
| 17 | readme | `cat >> ops.py <<'EOF'  from enum import Enum class Mode(Enum):     FAST = "fast"     SAFE = "safe"  @cli def run(mode: M` | 0 | 0.3 |
| 18 | readme | `mytool run` | 0 | 0.4 |
| 19 | readme | `mytool run --mode FAST` | 0 | 0.4 |
| 20 | readme | `mytool run --mode INVALID` | 2 | 0.4 |
| 21 | readme | `cat >> ops.py <<'EOF'  import urllib.parse, urllib.request  @cli def fetch(     url: str,     headers: dict[str, str] = ` | 0 | 0.4 |
| 22 | readme | `mytool fetch https://example.com --headers Authorization="Bearer eyJhbGci..." Accept=application/json --paging page=1 li` | 0 | 0.5 |
| 23 | readme | `mytool fetch https://example.com --paging page=two` | 2 | 0.4 |
| 24 | readme | `cat >> ops.py <<'EOF'  from pydantic import BaseModel  class Config(BaseModel):     host: str = "localhost"     port: in` | 0 | 0.3 |
| 25 | readme | `mytool serve` | 2 | 0.4 |
| 26 | inspect | `python - <<'PY' import pydantic; print(pydantic.__version__) PY` | 1 | 0.3 |
| 27 | workaround | `pip install pydantic` | 0 | 2.5 |
| 28 | workaround | `mytool serve` | 0 | 0.4 |
| 29 | readme | `mytool serve --host acme.local --port 9000 --tls` | 0 | 0.5 |
| 30 | readme | `cliche ls` | 0 | 0.4 |
| 31 | readme | `cliche uninstall mytool` | 0 | 0.8 |
| 32 | inspect | `command -v calc && calc add 2 3 \|\| true` | 0 | 0.2 |
| 33 | readme | `cliche --cli` | 0 | 0.3 |
| 34 | readme | `cliche --llm-help` | 0 | 0.3 |
| 35 | readme | `cliche migrate` | 0 | 0.3 |
