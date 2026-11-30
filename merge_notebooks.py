
import nbformat
from pathlib import Path
import re

# Get all assignment notebooks
files = list(Path(".").glob("*.ipynb"))

# Exclude the final merged file
files = [
    f for f in files
    if f.name != "Merged_IP_Assignments.ipynb"
]

# Extract assignment number for correct ordering
def assignment_number(file):
    match = re.search(r"(\d+)", file.stem)
    return int(match.group(1)) if match else 999

files.sort(key=assignment_number)

# Create an empty notebook
merged = nbformat.v4.new_notebook()

for file in files:
    print("Merging:", file.name)

    notebook = nbformat.read(file, as_version=4)

    # Add assignment heading
    merged.cells.append(
        nbformat.v4.new_markdown_cell(
            f"# {file.stem.replace('_', ' ').title()}"
        )
    )

    # Add all original cells
    merged.cells.extend(notebook.cells)

# Save the final notebook
nbformat.write(merged, "Merged_IP_Assignments.ipynb")

print(f"\nSuccessfully merged {len(files)} notebooks!")
