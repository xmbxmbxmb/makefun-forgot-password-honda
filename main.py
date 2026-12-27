# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'I locked out your 2014 Honda plate after 3 tries because you taped it under your keyboard; now I keep your photos.'
assert 1 <= len(ENTRY) <= 140

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-forgot-password-honda.
# Revision alpha for makefun-forgot-password-honda.
# Revision beta for makefun-forgot-password-honda.
# Revision beta for makefun-forgot-password-honda.
