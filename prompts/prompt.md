# TASK: HIGH-FIDELITY MARKDOWN-TO-NOTEBOOK MIRRORING

**Objective**: Recursively convert every `.md` file in `E:\Projects\Fundamentals-of-ml\content` into a dedicated `.ipynb` file.

## 1. DIRECTORY PARALLELISM

- **Mirroring**: For every directory in the source, create a corresponding directory in the output path (e.g., `E:\Projects\Fundamentals-of-ml\notebooks`).
- **1:1 Mapping**: If `linear-algebra/vectors.md` exists, you MUST generate `linear-algebra/vectors.ipynb`. Do not skip files. Do not merge them.

## 2. CONTENT ATOMICITY (The 'No-Loss' Rule)

For each file conversion, you must treat the content as "Sacred":

- **Header Synthesis**: Parse the YAML frontmatter (Title, Complexity, Estimated Time). Inject this into the FIRST cell as a stylized Markdown block.
- **Section Integrity**: Every heading (`#`, `##`, `###`), list, and paragraph from the `.md` must be a separate Markdown cell in the `.ipynb` or part of a logically grouped one.
- **Math/HTML Preservation**:
  - Keep all LaTeX ($...$, $$...$$) exactly as is.
  - Keep all HTML `<div ...>` or `<h1 ...>` wrappers.
  - If there are code blocks (```python), they MUST be converted into functional Code Cells, not just Markdown text.

## 3. GLOBAL CONSISTENCY

- **Navigation**: At the bottom of every notebook, add a "Navigation" cell that links back to the `index.ipynb` of that specific module (e.g., back to Linear Algebra index).
- **Naming Convention**: Ensure the notebook filenames match the markdown filenames exactly (replacing `.md` with `.ipynb`).

## 4. BATCH VERIFICATION

After the process, provide a summary table:
| Module | .md Files Count | .ipynb Created | Status |
| :--- | :--- | :--- | :--- |
| Linear Algebra | 20 | 20 | [Success/Fail] |
| Calculus | 15 | 15 | [Success/Fail] |
... etc.

**IF THE COUNTS DO NOT MATCH, AUDIT THE MISSING FILES AND CONVERT THEM IMMEDIATELY.**
