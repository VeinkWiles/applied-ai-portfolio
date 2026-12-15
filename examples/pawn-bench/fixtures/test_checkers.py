#!/usr/bin/env python3
"""Run the published stdlib checkers on the synthetic fixture.

This is not a pawn-bench task rerun. It does not use Quaternius packs,
a Nextimus checkout, Blender, or a model host.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent / "tools"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE))

from generate_fixture import SEAM_BONES, _seam_strips, _write_glb, generate  # noqa: E402
import glb_check as gc  # noqa: E402
import kit_check as kc  # noqa: E402

SEAM_REGIONS = {"body_torso", "body_legs"}


def seam_gate(path: Path) -> tuple[bool, float, str]:
    """The seam verdict kit_check.py gives a kit, as (passes, score, text).

    Uses kit_check.seam_check when it exists. A kit_check.py from before 2026-12-14 has no seam_check; for
    that one this applies the gate its main() used (seam_share alone), so the same test can be run against
    the old checker to show the bug.
    """
    g, bins = gc.load(str(path))
    if hasattr(kc, "seam_check"):
        ok, detail, numbers = kc.seam_check(g, bins, SEAM_REGIONS)
        matched, expected = numbers["accounted"]
        return ok, (matched / expected if expected else 0.0), detail
    exact, total = kc.seam_share(g, bins, SEAM_REGIONS)
    share = exact / total if total else 0.0
    ok = total > 0 and share >= kc.SEAM_MIN
    return ok, share, f"{exact} of {total} seam vertices still meet ({share:.0%}, need {kc.SEAM_MIN:.0%}) [pre-fix check: seam_share only]"


def run_glb_check(out_glb: Path, src_glb: Path, *extra: str) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(TOOLS / "glb_check.py"), str(out_glb), str(src_glb), *extra]
    return subprocess.run(cmd, text=True, capture_output=True)


def expect(ok: bool, proc: subprocess.CompletedProcess, label: str, must_contain: str | None = None) -> None:
    print(f"--- {label} (exit {proc.returncode}) ---")
    out = (proc.stdout or "") + (proc.stderr or "")
    print(out, end="" if out.endswith("\n") or not out else "\n")
    if ok and proc.returncode != 0:
        raise SystemExit(f"FAIL: {label}: expected success, got exit {proc.returncode}")
    if not ok and proc.returncode == 0:
        raise SystemExit(f"FAIL: {label}: expected checker failure, got exit 0")
    if must_contain and must_contain not in out:
        raise SystemExit(f"FAIL: {label}: output did not contain {must_contain!r}")


def main() -> int:
    paths = generate(HERE)
    print("Synthetic fixture generated (not Quaternius; not a bench rerun).")
    for k, p in paths.items():
        print(f"  {k}: {p.name} ({p.stat().st_size} bytes)")

    good = run_glb_check(paths["good"], paths["source"], "--max-tris", "20", "--max-surfaces", "6")
    expect(True, good, "glb_check good export under a 20-triangle cap", "ALL CHECKS PASS")

    tight = run_glb_check(paths["good"], paths["source"], "--max-tris", "4", "--max-surfaces", "6")
    expect(False, tight, "glb_check same export under a 4-triangle cap", "FAIL  budget")

    collapsed = run_glb_check(paths["collapsed"], paths["source"], "--max-tris", "20", "--max-surfaces", "6")
    expect(False, collapsed, "glb_check collapsed export vs source", "FAIL  shape")

    g_ok, bins_ok = gc.load(str(paths["seams_ok"]))
    ex_ok, tot_ok = kc.seam_share(g_ok, bins_ok, SEAM_REGIONS)
    share_ok = ex_ok / tot_ok if tot_ok else 0.0
    print(f"--- kit_check.seam_share on coincident regions: {ex_ok} of {tot_ok} ({share_ok:.0%}, need {kc.SEAM_MIN:.0%}) ---")
    if tot_ok <= 0 or share_ok < kc.SEAM_MIN:
        raise SystemExit(f"FAIL: coincident seam fixture should meet {kc.SEAM_MIN:.0%}, got {ex_ok}/{tot_ok}")

    g_bad, bins_bad = gc.load(str(paths["seams_cracked"]))
    ex_bad, tot_bad = kc.seam_share(g_bad, bins_bad, SEAM_REGIONS)
    share_bad = ex_bad / tot_bad if tot_bad else 0.0
    print(f"--- kit_check.seam_share on cracked regions: {ex_bad} of {tot_bad} ({share_bad:.0%}, need {kc.SEAM_MIN:.0%}) ---")
    if tot_bad > 0 and share_bad >= kc.SEAM_MIN:
        raise SystemExit(f"FAIL: cracked seam fixture should fall below {kc.SEAM_MIN:.0%}, got {ex_bad}/{tot_bad}")
    if tot_bad <= 0:
        raise SystemExit("FAIL: cracked seam fixture produced no seam vertices to score")

    unskinned = run_glb_check(paths["unskinned"], paths["source"], "--max-tris", "20", "--max-surfaces", "6")
    expect(False, unskinned, "glb_check missing skinning", "FAIL  skinned")

    surfaces = run_glb_check(paths["two_surfaces"], paths["source"], "--max-tris", "40", "--max-surfaces", "1")
    expect(False, surfaces, "glb_check surface limit (2 surfaces, max 1)", "FAIL  budget")

    corrupted = run_glb_check(paths["corrupted"], paths["source"], "--max-tris", "20", "--max-surfaces", "6")
    expect(False, corrupted, "glb_check corrupted input", "FAIL  input")

    def seam_case(label, path, should_pass):
        g, bins = gc.load(str(path))
        exact, total = kc.seam_share(g, bins, SEAM_REGIONS)
        share = exact / total if total else 0.0
        print(f"--- kit_check.seam_share {label}: {exact} of {total} ({share:.0%}, need {kc.SEAM_MIN:.0%}) ---")
        if total <= 0:
            raise SystemExit(f"FAIL: {label}: no seam vertices to score")
        if should_pass and share < kc.SEAM_MIN:
            raise SystemExit(f"FAIL: {label}: expected to meet {kc.SEAM_MIN:.0%}, got {exact}/{total}")
        if not should_pass and share >= kc.SEAM_MIN:
            raise SystemExit(f"FAIL: {label}: expected to fall below {kc.SEAM_MIN:.0%}, got {exact}/{total}")

    seam_case("threshold boundary at 85%", paths["seams_at_limit"], True)
    seam_case("threshold boundary below 85%", paths["seams_below_limit"], False)

    # Seam gap regression (2026-12-14). seam_share only counts open-edge vertices within SEAM_NEAR (1 cm) of
    # the neighboring region, so a vertex moved further than that leaves the total and the score went UP.
    # The same 4 of 20 cut vertices moved 5 mm and then 20 mm: both are gaps, and both must fail.
    print("--- seam gap regression: 4 of 20 cut vertices moved (body_torso / body_legs) ---")
    gap_scores = {}
    for label, key in (("5 mm", "seams_gap_5mm"), ("20 mm", "seams_gap_20mm")):
        g, bins = gc.load(str(paths[key]))
        exact, total = kc.seam_share(g, bins, SEAM_REGIONS)
        ok, score, detail = seam_gate(paths[key])
        gap_scores[label] = score
        print(f"  {label:>5s} gap: seam_share {exact} of {total}; verdict {'PASS' if ok else 'FAIL'}: {detail}")
        if ok:
            raise SystemExit(f"FAIL: seam gap regression: a {label} gap passed the seam check ({detail})")
    if gap_scores["20 mm"] > gap_scores["5 mm"]:
        raise SystemExit(f"FAIL: seam gap regression: the 20 mm gap scored better than the 5 mm gap "
                         f"({gap_scores['20 mm']:.0%} > {gap_scores['5 mm']:.0%})")

    # The same 4 vertices moved by 0 to 90 mm: the score may never rise as the gap grows, and every gap must
    # fail. Each strip is 100 mm tall, so the sweep stops short of 100 mm, where the moved vertices would land
    # on the strip's other row and merge with it (the fixture folding, not a gap).
    sweep_dir = Path(tempfile.mkdtemp(prefix="pawn-seam-sweep-"))
    previous = None
    print("--- seam gap sweep: 4 of 20 cut vertices moved by 0-90 mm ---")
    for mm in (0, 1, 2, 5, 9, 11, 20, 50, 90):
        path = sweep_dir / f"seam_gap_{mm}mm.glb"
        _write_glb(path, _seam_strips(20, n_shifted=4, shift=mm / 1000.0), bones=SEAM_BONES)
        ok, score, detail = seam_gate(path)
        print(f"  {mm:>3d} mm: {'PASS' if ok else 'FAIL'}: {detail}")
        if mm == 0 and not ok:
            raise SystemExit(f"FAIL: seam gap sweep: a closed seam failed ({detail})")
        if mm > 0 and ok:
            raise SystemExit(f"FAIL: seam gap sweep: a {mm} mm gap passed the seam check ({detail})")
        if previous is not None and score > previous[1]:
            raise SystemExit(f"FAIL: seam gap sweep: the score rose from {previous[1]:.0%} at {previous[0]} mm "
                             f"to {score:.0%} at {mm} mm")
        previous = (mm, score)

    # The other seam fixtures through the same verdict.
    for label, key, should_pass in (("coincident boxes", "seams_ok", True), ("cracked boxes", "seams_cracked", False),
                                    ("strips at 85%", "seams_at_limit", True), ("strips below 85%", "seams_below_limit", False)):
        ok, score, detail = seam_gate(paths[key])
        print(f"--- seam verdict {label}: {'PASS' if ok else 'FAIL'}: {detail} ---")
        if ok != should_pass:
            raise SystemExit(f"FAIL: seam verdict {label}: expected {'pass' if should_pass else 'fail'}, got {detail}")

    # kit_check classifies seam vertices with its own copy of pare_lib's bone-to-region table (pare_lib needs
    # Blender, so it cannot be imported here). The two copies must agree.
    if hasattr(kc, "BONE_REGIONS"):
        import ast
        tree = ast.parse((TOOLS / "pare_lib.py").read_text())
        pare_regions = next(ast.literal_eval(n.value) for n in tree.body
                            if isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "REGIONS" for t in n.targets))
        if pare_regions != kc.BONE_REGIONS:
            raise SystemExit(f"FAIL: kit_check.BONE_REGIONS {kc.BONE_REGIONS} differs from pare_lib.REGIONS {pare_regions}")
        print("--- kit_check.BONE_REGIONS matches pare_lib.REGIONS ---")

    scratch = Path(tempfile.mkdtemp(prefix="pawn-fixture-"))
    # Invalid manifest: kit_check should fail in the names/manifest step without source art.
    bad_man = scratch / "synthetic_invalid_manifest.json"
    bad_man.write_text('{"not": "a kit manifest"}\n')
    man_proc = subprocess.run(
        [sys.executable, str(TOOLS / "kit_check.py"), str(paths["good"]), str(bad_man)],
        text=True, capture_output=True,
    )
    expect(False, man_proc, "kit_check invalid manifest", "FAIL  names")

    # Duplicate slot: kit_loadout refuses two pieces in the same slot.
    dup_man = scratch / "synthetic_dup_slot.json"
    dup_glb = paths["good"]
    dup_out = scratch / "synthetic_dup_slot_out.glb"
    dup_man.write_text(
        '{"body": {"head": "h", "torso": "fixture_body", "arms": "a", "legs": "l", "feet": "f"},'
        ' "always": ["eyes"],'
        ' "pieces": {'
        '  "ranger_boots": {"set": "ranger", "slot": "feet", "meshes": ["m1"], "covers": ["feet"]},'
        '  "knight_feet": {"set": "knight", "slot": "feet", "meshes": ["m2"], "covers": ["feet"]}'
        '}}\n'
    )
    dup_proc = subprocess.run(
        [sys.executable, str(TOOLS / "kit_loadout.py"), str(dup_glb), str(dup_man), str(dup_out),
         "ranger_boots,knight_feet"],
        text=True, capture_output=True,
    )
    dup_text = (dup_proc.stdout or "") + (dup_proc.stderr or "")
    print(f"--- kit_loadout duplicate slot (exit {dup_proc.returncode}) ---")
    print(dup_text, end="" if dup_text.endswith("\n") or not dup_text else "\n")
    if dup_proc.returncode == 0:
        raise SystemExit("FAIL: kit_loadout duplicate slot: expected a non-zero exit")
    if "at most one piece per slot" not in dup_text:
        raise SystemExit("FAIL: kit_loadout duplicate slot: message missing")

    # Canonical source-art variable, with KIT_SOURCES as a fallback alias.
    import os
    saved_q, saved_k = os.environ.get("QUATERNIUS_SOURCE"), os.environ.get("KIT_SOURCES")
    try:
        os.environ["QUATERNIUS_SOURCE"] = "/synthetic/source-location"
        os.environ.pop("KIT_SOURCES", None)
        if kc.source_art_root() != "/synthetic/source-location":
            raise SystemExit(f"FAIL: QUATERNIUS_SOURCE was not honored: {kc.source_art_root()}")
        os.environ.pop("QUATERNIUS_SOURCE", None)
        os.environ["KIT_SOURCES"] = "/synthetic/kit-alias"
        if kc.source_art_root() != "/synthetic/kit-alias":
            raise SystemExit(f"FAIL: KIT_SOURCES fallback was not honored: {kc.source_art_root()}")
        print("--- kit_check.source_art_root honors QUATERNIUS_SOURCE and KIT_SOURCES fallback ---")
    finally:
        if saved_q is None: os.environ.pop("QUATERNIUS_SOURCE", None)
        else: os.environ["QUATERNIUS_SOURCE"] = saved_q
        if saved_k is None: os.environ.pop("KIT_SOURCES", None)
        else: os.environ["KIT_SOURCES"] = saved_k

    print("ALL FIXTURE TESTS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
