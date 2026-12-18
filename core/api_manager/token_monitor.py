
import json
from pathlib import Path
from datetime import datetime

ROOT_DIR = Path(__file__).resolve().parents[2]
USAGE_FILE = ROOT_DIR / "logs" / "token_usage.json"


def record_usage(response, department, agent):
    usage = getattr(response, "usage_metadata", None)

    if usage is None:
        print("\nToken usage tidak tersedia.")
        return

    input_tokens = usage.prompt_token_count or 0
    output_tokens = usage.candidates_token_count or 0
    total_tokens = usage.total_token_count or 0

    USAGE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if USAGE_FILE.exists():
        data = json.loads(USAGE_FILE.read_text(encoding="utf-8"))
    else:
        data = {
            "total_requests": 0,
            "total_input_tokens": 0,
            "total_output_tokens": 0,
            "total_tokens": 0,
            "departments": {}
        }

    data["total_requests"] += 1
    data["total_input_tokens"] += input_tokens
    data["total_output_tokens"] += output_tokens
    data["total_tokens"] += total_tokens

    dept = data["departments"].setdefault(
        department,
        {
            "requests": 0,
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0
        }
    )

    dept["requests"] += 1
    dept["input_tokens"] += input_tokens
    dept["output_tokens"] += output_tokens
    dept["total_tokens"] += total_tokens

    data["last_updated"] = datetime.now().isoformat()

    USAGE_FILE.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8"
    )

    print("\n========== TOKEN USAGE ==========")
    print(f"Divisi       : {department}")
    print(f"Agen         : {agent}")
    print(f"Input Token  : {input_tokens:,}")
    print(f"Output Token : {output_tokens:,}")
    print(f"Total Token  : {total_tokens:,}")
    print(f"Akumulasi    : {data['total_tokens']:,}")
    print("=================================")
