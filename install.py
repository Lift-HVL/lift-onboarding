"""Update release files without replacing locally edited assignments."""
from pathlib import Path
from hashlib import sha256
import shutil

known = {'assignments/assignment_01/main.py': ['26a6388e13ad0d8366c71f6ea75b3476f201041ece161a7921a5301f24d679a6'], 'assignments/assignment_02/main.py': ['453c840bede2c9ad105c472fa94dc46dc2092f14972583ba7772b19f5d3f350b'], 'assignments/assignment_02/test.py': ['ded1510cf83158a8ed2c9c85bedf44d3e947c02990432a296eb78807252e2abe'], 'assignments/assignment_03/main.py': ['caa8349d679db4c6a2b414964267ef5aab2766d141577d4636b2dfb10cebf7bd'], 'assignments/assignment_04/main.py': ['6caef53a2edbd1a429016022d3a4a87ee57c0d9c7daa309fc70ed97911688e0c'], 'assignments/assignment_05/main.py': ['9c7928f845d04cbd745ba81590e896a860969e377ba53eaff0be0a3fb467c2f7'], 'assignments/assignment_05/test.py': ['5a2265c1a060ebd99c313ab606544b2cc48f5579c39854b37e811fe467f475dc'], 'assignments/assignment_06/main.py': ['6f464acc6626dfd8d5d3344bf95b1cbb52f1a97d61795268745e86a58b0a3d1a', 'e314e72688507d640ca5e82eeedfa66c9422553ee7a0200a64205cc03f7c14c4'], 'assignments/assignment_07/main.py': ['79fdb6821ac70fa7116dfc24ced8b40e85a932e63d076084b560d925a07e43d4', 'e314e72688507d640ca5e82eeedfa66c9422553ee7a0200a64205cc03f7c14c4']}
source = Path(__file__).resolve().parent
target = Path.home() / "lift-workspace"
pending = []
files = []
for folder in ("assignments", "support", "docs"):
    for item in sorted((source / folder).rglob("*")):
        if not item.is_file() or "__pycache__" in item.parts:
            continue
        relative = item.relative_to(source)
        dest = target / relative
        if folder == "assignments" and dest.exists() and dest.stat().st_size:
            data = dest.read_bytes().replace(b"\r\n", b"\n")
            if data == item.read_bytes().replace(b"\r\n", b"\n"):
                continue
            if sha256(data).hexdigest() not in known.get(relative.as_posix(), []):
                pending.append(relative)
                continue
        files.append((item, dest))

for item, dest in files + [(source/"start.sh", target/"start.sh")]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(item, dest)
print("Installert i", target)
for relative in pending:
    print("Egen kode beholdt. Sammenlign med ny startfil:", source/relative)
