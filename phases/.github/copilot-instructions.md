<!-- .github/copilot-instructions.md: Guidance for AI coding agents working on this repo -->
# Copilot instructions for medical_image_analysis/phase_0day1

This repository is a very small, single-script learning project for basic medical image processing using OpenCV, NumPy, and Matplotlib. The guidance below captures the project structure, conventions, and useful examples so an AI coding agent can be productive immediately.

**Repository snapshot**:
- Key files: `day1_images_basics.py`, `requriment.txt` (dependency list)
- No package structure, tests, or CI are present.

**Big picture / intent**:
- This is a learning sandbox focused on image I/O and visualization with OpenCV and Matplotlib. Expect procedural, single-file code rather than a multi-module app.
- Typical data flow: read image with `cv2.imread()` (BGR), manipulate with `numpy` (arrays), and visualize with `matplotlib.pyplot` (RGB display requires color conversion).

**Important patterns and gotchas (project-specific)**:
- OpenCV uses BGR channels; Matplotlib expects RGB. When updating or adding visualization code, convert with `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)` before `plt.imshow()`.
- Dependencies are tracked in `requriment.txt` (note the filename spelling). Use that file when installing packages.
- Code is small and examples are likely inline; prefer minimal, non-invasive changes (add functions or a small CLI wrapper) rather than large architectural refactors unless requested.

**Developer workflows / commands (Windows PowerShell)**:
- Install dependencies: `python -m pip install -r requriment.txt`
- Run the main script: `python day1_images_basics.py`

**Patterns to follow when editing**:
- Keep changes compact and easy to run locally (single-file runnable examples are preferred).
- When adding visual outputs, ensure saved figures or images use explicit filenames and include `cv2.imwrite()` or `plt.savefig()` so effects are reproducible without GUI interaction.
- Preserve the existing naming conventions (lowercase filenames with underscores).

**Examples referencing repository files**:
- If you add a new example visualization in `day1_images_basics.py`, follow this pattern:

```python
# read and show an image in Matplotlib (convert BGR->RGB)
img = cv2.imread('example.jpg')
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(rgb)
plt.title('Example')
plt.show()
```

**Integration points & external dependencies**:
- No external services or APIs are integrated. All dependencies are Python libs listed in `requriment.txt` (OpenCV, NumPy, Matplotlib, Pillow, etc.).

**What an AI agent can do right away**:
- Fix small bugs or typos (for example, consider suggesting `requirements.txt` rename but preserve `requriment.txt` until user approves a rename).
- Add a tiny README that documents how to run the script and the dependency install command.
- Wrap the script's top-level code into functions and add a simple CLI using `argparse` so users can pass image filenames.

**When to ask for clarification**:
- Before renaming files (e.g., `requriment.txt` → `requirements.txt`) or introducing project-wide structural changes.
- If adding tests or CI: confirm whether the user wants to keep the repository lightweight or move toward a package layout.

If anything here is unclear or you want the agent to follow a stricter convention (for example, adding tests, renaming the dependency file, or converting to a package), tell me which direction and I will update the instructions and implement the change.
