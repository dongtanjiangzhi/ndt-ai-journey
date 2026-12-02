"""Print the runtime environment and key library versions.

Usage:
    .\.venv\Scripts\python.exe tools\check_env.py
"""

import platform
import sys


def line(key, value):
    print(f"{key:<14}{value}")


def main():
    print("=" * 48)
    print("ndt-ai-journey  environment check")
    print("=" * 48)
    line("Python", sys.version.split()[0])
    line("Executable", sys.executable)
    line("OS", f"{platform.system()} {platform.release()} ({platform.machine()})")
    print("-" * 48)

    libs = [
        ("numpy", "numpy"),
        ("cv2", "OpenCV"),
        ("matplotlib", "matplotlib"),
        ("sklearn", "scikit-learn"),
    ]
    missing = []
    for mod, name in libs:
        try:
            m = __import__(mod)
            line(name, getattr(m, "__version__", "unknown"))
        except Exception as e:  # not installed or broken: record and continue
            line(name, f"MISSING ({e.__class__.__name__})")
            missing.append(mod)

    print("-" * 48)
    if missing:
        print("missing:", ", ".join(missing))
        print("install: .\\.venv\\Scripts\\python.exe -m pip install -i "
              "https://pypi.tuna.tsinghua.edu.cn/simple " + " ".join(missing))
    else:
        print("all good, ready for L1")
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
