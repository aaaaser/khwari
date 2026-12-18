
from pathlib import Path
from datetime import datetime
import sys
import yaml

# Tentukan lokasi utama KHWARI terlebih dahulu
ROOT_DIR = Path(__file__).resolve().parents[4]

# Masukkan folder utama ke Python path
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Baru import modul dari core
from core.api_manager.token_monitor import record_usage
from core.api_manager.gemini_client import get_gemini_client

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.yaml"
PROMPT_FILE = BASE_DIR / "system_prompt.md"
REPORT_DIR = BASE_DIR / "reports"


def load_agent():
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    with open(PROMPT_FILE, "r", encoding="utf-8") as file:
        system_prompt = file.read()

    return config, system_prompt


def save_report(question, answer):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = REPORT_DIR / f"riset_{timestamp}.md"

    content = f"""# Laporan Riset RIZAL

Tanggal: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

## Pertanyaan
{question}

## Hasil Riset
{answer}
"""

    report_file.write_text(content, encoding="utf-8")
    return report_file


def run_agent():
    config, system_prompt = load_agent()
    identity = config["agent"]
    department = identity["department"]

    model_name = config.get("model", {}).get(
        "name", "gemini-2.5-flash"
    )

    client = get_gemini_client(department)

    print("=" * 55)
    print(f"KHWARI | {identity['name']} - {identity['role']}")
    print(f"Divisi: {department.upper()}")
    print(f"Model: {model_name}")
    print("=" * 55)
    print("Ketik pertanyaan untuk memulai riset.")
    print("Ketik 'keluar' untuk mengakhiri.\n")

    while True:
        question = input("AA > ").strip()

        if question.lower() in ["keluar", "exit", "quit"]:
            print("RIZAL: Sesi riset diakhiri.")
            break

        if not question:
            continue

        try:
            print("\nRIZAL sedang menganalisis...\n")

            response = client.models.generate_content(
                model=model_name,
                contents=question,
                config={
                    "system_instruction": system_prompt
                },
            )

            answer = response.text or "Tidak ada jawaban yang dihasilkan."

            record_usage(
    response=response,
    department=department,
    agent=identity["name"]
)

            print("=" * 55)
            print("HASIL ANALISIS RIZAL")
            print("=" * 55)
            print(answer)
            print("=" * 55)

            save_choice = input(
                "\nSimpan hasil ini sebagai laporan? (y/n): "
            ).strip().lower()

            if save_choice == "y":
                report_path = save_report(question, answer)
                print(f"Laporan disimpan: {report_path}")

            print()

        except Exception as error:
            print(f"\nTerjadi kesalahan: {error}\n")


if __name__ == "__main__":
    run_agent()
