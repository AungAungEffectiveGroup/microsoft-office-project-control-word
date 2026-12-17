# DOCX-to-Markdown GitHub Action

`docx-to-markdown.yml` runs when a `.docx` file is added or modified on `main`. It installs `Pandoc`, converts each changed DOCX beside its source file with the same basename, and commits the generated `.md` files as `github-actions[bot]`.

Example:

```text
templates/Project Brief.docx
        ↓
templates/Project Brief.md
```

The generated Markdown contains a source path, converter metadata, and conversion notes. Update the `.docx` source rather than editing the generated `.md` directly; the next DOCX commit will regenerate it.

The workflow can also be started manually from the repository **Actions** tab with `workflow_dispatch`. Manual runs do not discover every historical DOCX automatically; they convert DOCX files changed in the triggering push. To regenerate an existing file, make a meaningful DOCX commit or run the repository-side converter locally:

```bash
sudo apt-get install pandoc
python3 .github/scripts/convert_docx_to_markdown.py "path/to/file.docx"
```

After every generated file, review headings, tables, links, comments, Track Changes, fields, headers, footers, and page layout before treating the Markdown as approved source.
