import os
from pathlib import Path

ENV_FILE = Path(__file__).parent.parent / "local.env"

def load_env():
    if not ENV_FILE.exists():
        raise FileNotFoundError(f"Environment file not found:{ENV_FILE}")

    with ENV_FILE.open(encoding = "utf-8") as file:
        for line in file:
            line= line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key,value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())
