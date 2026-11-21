"""Inject inline Plain-English Intuition, Concrete Numerical Walkthroughs,
and Common Pitfalls into every theory section of Chapters 1–30.
"""
from enhancements import md_runs


def apply_pedagogy(chapters):
    from pedagogy_vol1_3 import PEDAGOGY_VOL1_3
    from pedagogy_vol4_5 import PEDAGOGY_VOL4_5

    all_ped = {}
    all_ped.update(PEDAGOGY_VOL1_3)
    all_ped.update(PEDAGOGY_VOL4_5)

    applied = 0
    for ch in chapters:
        if ch["num"] == 0:
            continue
        for sec in ch.get("sections", []):
            entry = all_ped.get(sec["num"])
            if not entry:
                continue
            blocks = sec.get("blocks", [])
            if any(b.get("type") in ("intuition", "walkthrough", "pitfall") for b in blocks):
                continue

            intuition_blk = {"type": "intuition", "runs": md_runs(entry["intuition"])}
            walk_blk = {
                "type": "walkthrough",
                "title": entry["walkthrough_title"],
                "steps": [md_runs(s) for s in entry["walkthrough"]],
            }
            pitfall_blk = {"type": "pitfall", "runs": md_runs(entry["pitfall"])}

            # Place intuition at the very start of the theory section.
            new_blocks = [intuition_blk] + list(blocks)

            # Place walkthrough + pitfall right before any trailing theorem block in the section
            # (or at the end if there is no theorem block in this section).
            thm_idx = next(
                (i for i, b in enumerate(new_blocks) if b.get("type") == "theorem"),
                None,
            )
            if thm_idx is not None:
                new_blocks = (
                    new_blocks[:thm_idx]
                    + [walk_blk, pitfall_blk]
                    + new_blocks[thm_idx:]
                )
            else:
                new_blocks.extend([walk_blk, pitfall_blk])

            sec["blocks"] = new_blocks
            applied += 1

    print(f"apply_pedagogy: enriched {applied} / {len(all_ped)} theory sections")
