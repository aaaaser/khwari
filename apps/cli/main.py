
import os
import sys
import subprocess
from pathlib import Path

import yaml


ROOT_DIR = Path(__file__).resolve().parents[2]

RIZAL_CONFIG = (
    ROOT_DIR
    / "divisions"
    / "jinggatech"
    / "agents"
    / "research"
    / "config.yaml"
)

RIZAL_SCRIPT = (
    ROOT_DIR
    / "divisions"
    / "jinggatech"
    / "agents"
    / "research"
    / "agent.py"
)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print("=" * 55)
    print("              KHWARI AI ECOSYSTEM")
    print("          MULTI-AGENT INTELLIGENCE SYSTEM")
    print("=" * 55)


def get_agent_status(config_path):
    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file) or {}

        agent = config.get("agent", {})

        if not agent.get("id"):
            raise ValueError("ID agent tidak ditemukan.")

        return agent.get("enabled", True)

    except (OSError, yaml.YAMLError, ValueError) as error:
        print(f"\nGagal membaca konfigurasi agent: {error}")
        return None


def run_rizal():
    status = get_agent_status(RIZAL_CONFIG)

    if status is None:
        input("\nTekan Enter untuk kembali...")
        return

    if not status:
        print("\n[!] RIZAL sedang NONAKTIF.")
        print("Aktifkan RIZAL melalui Dashboard KHWARI.")
        input("\nTekan Enter untuk kembali...")
        return

    if not RIZAL_SCRIPT.exists():
        print("\n[!] File agent RIZAL tidak ditemukan.")
        input("\nTekan Enter untuk kembali...")
        return

    print("\nMenjalankan RIZAL...\n")

    try:
        subprocess.run(
            [sys.executable, str(RIZAL_SCRIPT)],
            cwd=ROOT_DIR,
            check=False
        )
    except OSError as error:
        print(f"\nGagal menjalankan RIZAL: {error}")

    input("\nTekan Enter untuk kembali...")


def jinggatech():
    while True:
        clear()
        header()

        print("\nJINGGATECH DEPARTMENT")

        status = get_agent_status(RIZAL_CONFIG)

        if status is True:
            print("[1] RIZAL - Research Agent [AKTIF]")
        elif status is False:
            print("[1] RIZAL - Research Agent [NONAKTIF]")
        else:
            print("[1] RIZAL - Research Agent [ERROR]")

        print("[0] Back")

        choice = input("\nKHWARI/JINGGATECH > ")

        if choice == "1":
            run_rizal()

        elif choice == "0":
            break


def main():
    while True:
        clear()
        header()

        print("\nMAIN MENU")
        print("[1] JINGGATECH")
        print("[2] PERSONAL")
        print("[3] CREAJI")
        print("[4] AGENT MANAGEMENT")
        print("[5] API MANAGEMENT")
        print("[6] STORAGE MANAGER")
        print("[7] SYSTEM MONITOR")
        print("[0] EXIT")

        choice = input("\nKHWARI > ")

        if choice == "1":
            jinggatech()

        elif choice == "0":
            print("\nKHWARI shutdown.")
            break

        else:
            print("\nMenu ini belum tersedia.")
            input("Tekan Enter untuk kembali...")


if __name__ == "__main__":
    main()
