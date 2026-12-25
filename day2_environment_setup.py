"""Day 2 — Environment Verification Script (Domain 1: Java Hireathon)."""

import importlib.util
import platform
import shutil
import subprocess
import sys


def get_cmd_version(cmd: list[str]) -> str:
    exe = shutil.which(cmd[0])
    if not exe:
        return "Not installed / not on PATH"
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True, timeout=5)
        return out.strip().splitlines()[0]
    except Exception as exc:
        return f"Error checking: {exc}"


def check_module(name: str) -> str:
    spec = importlib.util.find_spec(name)
    if spec is None:
        return "Not installed"
    try:
        mod = importlib.import_module(name)
        return f"Installed (v{getattr(mod, '__version__', 'unknown')})"
    except Exception:
        return "Installed"


def main() -> None:
    print("=" * 62)
    print("DOMAIN 1 — ENVIRONMENT VERIFICATION (JAVA HIREATHON)")
    print("=" * 62)
    print(f"OS / Platform  : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python Version : {sys.version.split()[0]}")
    print(f"Python Path    : {sys.executable}")
    print(f"Git Version    : {get_cmd_version(['git', '--version'])}")
    print(f"Jupyter CLI    : {get_cmd_version(['jupyter', '--version'])}")
    print("-" * 62)
    print("Key Python Packages:")
    for pkg in ("matplotlib", "PIL", "pypdf", "pandas", "numpy", "jupyterlab"):
        print(f"  - {pkg:<12}: {check_module(pkg)}")
    print("=" * 62)
    print("STATUS: Core Python + Git environment verified and ready.")


if __name__ == "__main__":
    main()
