# readme-stranger report: `https://github.com/steambap/png-to-ico`

**Verdict: ⚠️ works_with_gaps**  (model: gpt-5.5, 15 commands)

The package installed with the README install command, and the `npx` CLI plus JavaScript API examples worked once PNG input files were supplied. The main actionable problem is that the plain `png-to-ico` command shown under “npm script” is not directly runnable after the documented local dev install unless it is actually run inside an npm script or via `npx`/`node_modules/.bin`.

## Findings

### 1. ❌ After `npm install --save-dev png-to-ico`, the binary is installed locally under `node_modules/.bin` and is not available as a bare shell command. The README labels this as an “npm script” but shows only the command body, not a `package.json` script or an `npm run ...` invocation.
- **Category:** `wrong_command`  **README step:** usage npm script: png-to-ico electron.png > app.ico
- **Fix:** Either show it as a real package.json script, e.g. `"build-icon": "png-to-ico electron.png > app.ico"` followed by `npm run build-icon`, or tell users to run `npx png-to-ico -- electron.png > app.ico` / `./node_modules/.bin/png-to-ico electron.png > app.ico`.

```
Command: `png-to-ico electron.png > app.ico`
Error: `bash: line 5: png-to-ico: command not found`
```

### 2. ℹ️ The examples assume the reader has PNG inputs with these names in the current directory. In a fresh checkout, running the `npx` example literally fails until an input PNG is supplied.
- **Category:** `missing_step`  **README step:** usage examples using electron.png, electron16x16.png, and electron32x32.png
- **Fix:** Consider adding a sentence before the examples such as “Replace `electron.png` with the path to your PNG file,” or make the checkout example runnable by using an existing sample path, e.g. `npx png-to-ico -- test/electron.png > app.ico`. Similarly, clarify that `electron16x16.png` and `electron32x32.png` are example input files the user must provide.

```
Command: `npx png-to-ico -- electron.png > app.ico`
Error includes: `Error: electron.png is not a valid PNG file.` and cause `ENOENT: no such file or directory, open 'electron.png'`
```

## Commands the README did not give

A stranger had to come up with these on their own:

- `cp test/electron.png electron.png`  (during: usage examples need electron.png input; exit 0)
- `cp electron.png electron16x16.png`  (during: usage controlled sizes example: provide electron16x16.png input; exit 0)
- `cp electron.png electron32x32.png`  (during: usage controlled sizes example: provide electron32x32.png input; exit 0)

## Everything that was run

| # | kind | command | exit | s |
|---|---|---|---|---|
| 1 | inspect | `pwd && ls -la && find . -maxdepth 2 -type f \| sed 's#^./##' \| sort \| head -50` | 0 | 0.3 |
| 2 | readme | `npm install --save-dev png-to-ico` | 0 | 4.8 |
| 3 | readme | `png-to-ico electron.png > app.ico` | 127 | 0.2 |
| 4 | readme | `npx png-to-ico -- electron.png > app.ico` | 1 | 0.8 |
| 5 | workaround | `cp test/electron.png electron.png` | 0 | 0.2 |
| 6 | readme | `npx png-to-ico -- electron.png > app.ico` | 0 | 0.8 |
| 7 | inspect | `ls -l app.ico && file app.ico` | 0 | 0.2 |
| 8 | inspect | `cat package.json` | 0 | 0.2 |
| 9 | readme | `cat > programming-usage.js <<'EOF' import fs from 'fs'; import pngToIco from 'png-to-ico';  try {   const buf = await pn` | 0 | 0.2 |
| 10 | readme | `node programming-usage.js` | 0 | 0.3 |
| 11 | inspect | `find . -name '*16*png' -o -name '*32*png' -o -name '*.png' \| sort` | 0 | 0.2 |
| 12 | workaround | `cp electron.png electron16x16.png` | 0 | 0.3 |
| 13 | workaround | `cp electron.png electron32x32.png` | 0 | 0.2 |
| 14 | readme | `cat > controlled-sizes.js <<'EOF' import fs from 'fs'; import pngToIco from 'png-to-ico';  const buf = await pngToIco(['` | 0 | 0.2 |
| 15 | readme | `node controlled-sizes.js` | 0 | 0.3 |
