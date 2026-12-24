# Publishing `pdfcraft-dev` to PyPI

The distribution is **`pdfcraft-dev`** and it imports as `pdfcraft`. PyPI refuses the shorter name
because it is too close to the unrelated `pdf-craft`.

GitHub does the upload, from `.github/workflows/release.yml`, when a version tag is pushed. Nobody
needs a PyPI token.

## Once, to set up

1. On PyPI, open the project's **Publishing** page and add a GitHub publisher: owner
   `igaurav-dev`, repository `pdfcraft-python`, workflow `release.yml`, environment `pypi`.
2. On GitHub, under **Settings, Environments**, create `pypi` and add yourself as a required
   reviewer. Every release then waits for your approval before it uploads.

## Every release

1. Sync the contract, and bump the version if it changed:

   ```bash
   node ../pdfcraft/packages/contract/scripts/sync-polyglot.mjs .
   git diff --stat src/pdfcraft/_contract.py
   ```

2. Set the version in `src/pdfcraft/_version.py` and add a section for it to `CHANGELOG.md`.
3. Merge to `main`. The checks run; nothing is published.
4. Tag that commit, which starts the release:

   ```bash
   git tag -a v1.6.0 -m "pdfcraft-dev 1.6.0" && git push origin v1.6.0
   ```

5. Approve the `pypi` deployment on the run's page.

`./scripts/publish.sh --dry-run` runs the same checks on your machine. Without `--dry-run` it
uploads from there with your own login. Push the tag afterwards as well: GitHub sees that the version
is already on PyPI, uploads nothing, and adds the release notes.

## The rule that has no undo

**A version number on PyPI can never be reused**, even after deleting the release. A broken
1.3.0 means shipping 1.3.1, and 1.3.0 stays visible forever. `twine check` and a real
`pip install` from `dist/` are the two minutes that prevent it:

```bash
python3 -m venv /tmp/verify && /tmp/verify/bin/pip install dist/*.whl
/tmp/verify/bin/python -c "import pdfcraft; print(pdfcraft.__version__)"
```

## Keep in step

The three SDKs share a version line so a reader can tell at a glance whether their Python
client knows about the same contract as their TypeScript one. When the contract changes, sync
and release all three, or none.
