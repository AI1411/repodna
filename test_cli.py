import os
import subprocess as sp
import tempfile
from pathlib import Path

exe = Path(__file__).resolve().with_name("repodna")


def run(*args, code=0, **opts):
    p = sp.run([exe, *args], capture_output=True, text=True, timeout=10, **opts)
    assert p.returncode == code, (p.returncode, p.stdout, p.stderr)
    return p.stdout + p.stderr


with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    sp.check_call(["git", "init", "-q"])
    Path(".gitignore").write_text("skip.ts")
    Path("skip.ts").write_text("x")
    Path("empty.py").touch()
    Path("x.ts").write_text("1\n2")
    Path("link.ts").symlink_to("x.ts")
    assert "Files 2 Lines 2" in run("scan", ".")
    run("scan", "missing", code=2)
    Path("x.ts").write_text("1\n2\n3\n4\n5")
    Path("y.js").write_bytes(Path("x.ts").read_bytes())
    a = run("scan", ".", "--min-lines", "3")
    assert a.count("Duplicate") == 1 and "x.ts:1-5" in a
    assert a == run("scan", ".", "--min-lines", "3")
    Path("bad.py").write_bytes(b"\xff")
    assert "bad.py" in run("scan", ".", code=1)
    assert "TypeScript 1 files 5 lines" in run("scan", ".", code=1)
    run("scan", ".", "--min-lines", "1", code=2)
    import runpy

    mod = runpy.run_path(str(exe))
    # Simulate a hash collision; the native matcher checks line IDs.
    U = mod["U"]
    assert mod["stretch"]((U * 3)(1, 2, 3), 3, (U * 3)(1, 2, 4), 3, 0, 0, 3) == 2
    Path("bad.py").unlink()
    Path("a.ts").write_text("import './b'; if(x){} // if(x){}\n")
    Path("b.js").write_text("import './c'")
    Path("c.ts").write_text("import './a'; import 'pkg'")
    Path("d.ts").write_text("// import './d'")
    out = run("scan", ".")
    assert out.count("Cycle") == 1 and "a.ts -> b.js -> c.ts -> a.ts" in out
    assert "history unavailable" in out
    sp.check_call(["git", "add", "."])
    sp.check_call(
        [
            "git",
            "-c",
            "user.email=test@example.org",
            "-c",
            "user.name=test",
            "commit",
            "-qm",
            "initial",
        ]
    )
    assert "Review 2 a.ts changes 1 branches 1" in run("scan", ".")
print("CLI checks passed")

with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    assert run("scan") == run("scan", ".")
    for f in ["a a.ts", "b.ts"]:
        Path(f).write_text("x\ny")
    assert "Cycles 0" in run("scan", "--only", "cycles")
    assert "Duplicates 1" in run("scan", "--summary", "--min-lines", "2")
    assert "a a.ts:1:1" in run("scan", "--locations", "--min-lines", "2")
    run("scan", "--top", "0", code=2)
    sp.check_call(["git", "init", "-q"])
    sp.check_call(["git", "add", "."])
    sp.check_call(
        [
            "git",
            "-c",
            "user.email=test@example.org",
            "-c",
            "user.name=test",
            "commit",
            "-qm",
            "initial",
        ]
    )
    assert "Omitted 1" in run("scan", "--top", "1")
