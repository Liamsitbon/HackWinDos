#!/usr/bin/env python3
"""List WDK projects and explicitly declared ARM64 configurations at a Git ref."""

import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import subprocess
import xml.etree.ElementTree as ET


def inventory(repository, ref):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repository), *args])

    commit = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
    paths = git("ls-tree", "-r", "--name-only", "-z", commit).decode().split("\0")
    projects = []
    for path in sorted(path for path in paths if path.lower().endswith(".vcxproj")):
        root = ET.fromstring(git("show", f"{commit}:{path}"))
        configurations = sorted({
            element.attrib["Include"] for element in root.iter()
            if element.tag.rsplit("}", 1)[-1] == "ProjectConfiguration"
            and "|" in element.attrib.get("Include", "")
        })
        projects.append({
            "path": path,
            "family": PurePosixPath(path).parts[0],
            "configurations": configurations,
            "declares_arm64": any(conf.rsplit("|", 1)[1].upper() == "ARM64"
                                  for conf in configurations),
            "compiled_or_hardware_verified": False,
        })
    return {
        "commit": commit,
        "families": dict(sorted(Counter(p["family"] for p in projects).items())),
        "projects": projects,
        "arm64_projects": sum(p["declares_arm64"] for p in projects),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    print(json.dumps(inventory(args.repository, args.ref), indent=2))


if __name__ == "__main__":
    main()
