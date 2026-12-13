"""Reproduce the November and December analyses without changing saved outputs."""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def run(script, *args):
    subprocess.run([sys.executable, script.name, *args], cwd=script.parent,
                   check=True, stdout=sys.stderr)


def compare_tables(work, folder):
    source = ROOT / folder / "results"
    output = work / folder / "results"
    names = {p.name for p in source.glob("*.csv")}
    assert names and names == {p.name for p in output.glob("*.csv")}, folder
    for name in sorted(names):
        pd.testing.assert_frame_equal(pd.read_csv(source / name), pd.read_csv(output / name),
                                      check_exact=False, rtol=1e-9, atol=1e-11, obj=name)
    return len(names)


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Regenerate both models and compare tables")
    parser.add_argument("--figures", action="store_true", help="Rebuild all publication plots")
    args = parser.parse_args()
    os.environ["MPLBACKEND"] = "Agg"
    report = {"full_regeneration": args.full}
    with tempfile.TemporaryDirectory(prefix="bitcoin-financialization-") as temporary:
        work = Path(temporary)
        pooled, expanded = work / "model", work / "expanded"
        shutil.copytree(ROOT / "model", pooled)
        expanded.mkdir()
        for path in (ROOT / "expanded").glob("*.py"):
            shutil.copy2(path, expanded)
        if args.full:
            for path in (pooled / "results").glob("*.csv"):
                path.unlink()
            run(pooled / "run_experiments.py")
            report["pooled_tables"] = compare_tables(work, "model")
        run(pooled / "tests/verify.py")
        report["pooled_checks"] = json.loads((pooled / "results/verification.json").read_text())
        assert report["pooled_checks"]["all_passed"]
        out = expanded / "results"
        out.mkdir(exist_ok=True)
        if args.full:
            run(expanded / "model.py")
        else:
            for path in (ROOT / "expanded/results").glob("*.csv"):
                shutil.copy2(path, out)
        run(expanded / "compare_original.py", str(pooled / "src/model.py"))
        report["pooled_restriction"] = json.loads((out / "original_check.json").read_text())
        if args.full or args.figures:
            run(expanded / "manuscript.py")
            report["review_counts"] = json.loads((out / "counts.json").read_text())
            assert report["review_counts"] == json.loads((ROOT / "expanded/results/counts.json").read_text())
        if args.full:
            report["expanded_tables"] = compare_tables(work, "expanded")
            report["expanded_checks"] = json.loads((out / "verification.json").read_text())
        if args.figures:
            pub = work / "publication"
            shutil.copytree(ROOT / "publication", pub)
            for path in (pub / "data").glob("*.csv"):
                shutil.copy2(pooled / "results" / path.name, path)
            for fmt in ("png", "svg", "pdf"):
                shutil.rmtree(pub / fmt)
            run(pub / "make_figures.py")
            for script in ("figures.py", "art.py", "mono.py"):
                run(expanded / script)
            for folder in ("publication", "expanded"):
                plots = [p.relative_to(ROOT) for p in (ROOT / folder).rglob("*")
                         if p.suffix in {".png", ".svg", ".pdf"}]
                assert plots and all((work / p).stat().st_size > 0 for p in plots)
                report[folder + "_exports_rebuilt"] = len(plots)
        report["all_passed"] = True
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
