
import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print("=" * 55)
    print("              KHWARI AI ECOSYSTEM")
    print("          MULTI-AGENT INTELLIGENCE SYSTEM")
    print("=" * 55)


def jinggatech():
    while True:
        clear()
        header()
        print("\nJINGGATECH DEPARTMENT")
        print("[1] RIZAL - Research Agent")
        print("[0] Back")

        choice = input("\nKHWARI/JINGGATECH > ")

        if choice == "1":
            os.system(
                "python divisions/jinggatech/agents/research/agent.py"
            )
            input("\nTekan Enter untuk kembali...")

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
