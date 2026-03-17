import time
import os

RESET     = "\033[0m"
BOLD      = "\033[1m"
RED       = "\033[91m"
GREEN     = "\033[92m"
YELLOW    = "\033[93m"
CYAN      = "\033[96m"
WHITE     = "\033[97m"
GRAY      = "\033[90m"
BG_GREEN  = "\033[42m"
BG_RED    = "\033[41m"
BG_YELLOW = "\033[43m"
BG_BLUE   = "\033[44m"

QUEEN = "♛"
DOT   = "·"

steps      = 0
backtracks = 0
solutions  = 0
placements = 0


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def is_safe(board, row, col):
    for r in range(row):
        if board[r] == col:
            return False
        if abs(board[r] - col) == abs(r - row):
            return False
    return True


def attacked_cells(board, row, n):
    cells = set()
    for r in range(row):
        qcol = board[r]
        for rr in range(n):
            cells.add((rr, qcol))
        for d in range(1, n):
            for dr, dc in [(-1,-1), (-1,1), (1,-1), (1,1)]:
                rr, cc = r + dr*d, qcol + dc*d
                if 0 <= rr < n and 0 <= cc < n:
                    cells.add((rr, cc))
        for cc in range(n):
            cells.add((r, cc))
    return cells


def draw(board, n, row, col, status, delay):
    clear()
    under_attack = attacked_cells(board, row, n)

    print(f"\n{BOLD}{CYAN}  ╔{'═'*(n*4+2)}╗")
    print(f"  ║{'N-QUEENS  BACKTRACKING':^{n*4+2}}║")
    print(f"  ╚{'═'*(n*4+2)}╝{RESET}\n")

    print(f"  {BOLD}N = {n}   "
          f"{YELLOW}Langkah: {steps:>4}{RESET}   "
          f"{RED}Backtrack: {backtracks:>3}{RESET}   "
          f"{GREEN}Solusi: {solutions:>2}{RESET}\n")

    print("     " + "".join(f" {GRAY}{c}{RESET}  " for c in range(n)))
    print("    ┌" + "───┬" * (n - 1) + "───┐")

    for r in range(n):
        line = f" {GRAY}{r}{RESET}  │"
        for c in range(n):
            char  = DOT
            fg    = ""
            bg    = ""

            if r < row and board[r] == c:
                char, fg, bg = QUEEN, BOLD + WHITE, BG_BLUE
            elif r == row and c == col:
                char = QUEEN
                if status == "try":
                    bg, fg = BG_YELLOW, BOLD + WHITE
                elif status == "place":
                    bg, fg = BG_GREEN, BOLD + WHITE
                elif status == "fail":
                    bg, fg = BG_RED, BOLD + WHITE
            elif r >= row and (r, c) in under_attack:
                char, fg = "×", RED

            line += f"{bg}{fg} {char} {RESET}│"

        print(line)
        if r < n - 1:
            print("    ├" + "───┼" * (n - 1) + "───┤")

    print("    └" + "───┴" * (n - 1) + "───┘\n")

    messages = {
        "try":       f"{YELLOW}▶  Mencoba ({row},{col})...{RESET}",
        "place":     f"{GREEN}✔  Aman! Ratu ditempatkan di ({row},{col}) → lanjut baris {row+1}{RESET}",
        "fail":      f"{RED}✘  Konflik di ({row},{col}) → coba kolom berikutnya{RESET}",
        "backtrack": f"{RED}↩  Backtrack! Baris {row} buntu → kembali ke baris {row-1}{RESET}",
        "solution":  f"{BG_GREEN}{BOLD} ★  Solusi #{solutions} ditemukan!  {RESET}",
    }
    print(f"  {messages.get(status, '')}")

    print(f"\n  Legenda: "
          f"{BG_BLUE} {QUEEN} {RESET} Terpasang  "
          f"{BG_GREEN} {QUEEN} {RESET} Aman  "
          f"{BG_RED} {QUEEN} {RESET} Konflik  "
          f"{BG_YELLOW} {QUEEN} {RESET} Dicoba  "
          f"{RED}×{RESET} Terancam\n")

    time.sleep(delay)


def solve(board, row, n, delay, max_sol, result):
    global steps, backtracks, solutions, placements

    if row == n:
        solutions += 1
        result.append(board[:])
        draw(board, n, row - 1, board[row - 1], "solution", delay * 2)
        return solutions >= max_sol

    for col in range(n):
        steps += 1
        draw(board, n, row, col, "try", delay)

        if is_safe(board, row, col):
            placements += 1
            board[row] = col
            draw(board, n, row, col, "place", delay)

            if solve(board, row + 1, n, delay, max_sol, result):
                return True

            board[row] = -1
            backtracks += 1
            draw(board, n, row, col, "backtrack", delay * 1.5)
        else:
            draw(board, n, row, col, "fail", delay)

    return False


def show_summary(result, n):
    clear()
    print(f"\n{BOLD}{GREEN}  {'═'*50}")
    print(f"  {'HASIL AKHIR':^50}")
    print(f"  {'═'*50}{RESET}\n")
    print(f"  N = {n}  |  Solusi ditemukan: {GREEN}{len(result)}{RESET}\n")

    for i, sol in enumerate(result):
        print(f"  {CYAN}Solusi #{i+1}:{RESET}  {sol}")

    print(f"\n  {GRAY}Statistik:{RESET}")
    print(f"  {'─'*35}")
    print(f"  Total langkah       : {YELLOW}{steps}{RESET}")
    print(f"  Penempatan berhasil : {GREEN}{placements}{RESET}")
    print(f"  Backtrack           : {RED}{backtracks}{RESET}")
    print(f"  Solusi              : {GREEN}{solutions}{RESET}")
    print(f"  {'─'*35}\n")


def main():
    clear()
    print(f"\n{BOLD}{CYAN}")
    print("  ╔══════════════════════════════════════════╗")
    print("  ║      N-QUEENS BACKTRACKING SOLVER        ║")
    print("  ╚══════════════════════════════════════════╝")
    print(f"{RESET}")

    while True:
        try:
            n = int(input(f"  {BOLD}Masukkan nilai N (4–8): {RESET}"))
            if 4 <= n <= 8:
                break
            print(f"  {RED}N harus antara 4 dan 8.{RESET}")
        except ValueError:
            print(f"  {RED}Masukkan angka bulat.{RESET}")

    total_sol = {4: 2, 5: 10, 6: 4, 7: 40, 8: 92}
    print(f"\n  {BOLD}Kecepatan visualisasi:{RESET}")
    print(f"  {YELLOW}1{RESET} = Lambat (0.5 dtk)   {YELLOW}2{RESET} = Normal (0.2 dtk)   {YELLOW}3{RESET} = Cepat (0.05 dtk)")
    speed = input(f"  {BOLD}Pilihan [default=2]: {RESET}").strip()
    delay = {"1": 0.5, "2": 0.2, "3": 0.05}.get(speed, 0.2)

    print(f"\n  {BOLD}Berhenti setelah berapa solusi?{RESET}")
    print(f"  {GRAY}(Papan {n}×{n} punya {total_sol.get(n, '?')} solusi total | 0 = cari semua){RESET}")
    try:
        raw = input(f"  {BOLD}Pilihan [default=1]: {RESET}").strip()
        max_sol = int(raw) if raw else 1
        if max_sol == 0:
            max_sol = 9999
    except ValueError:
        max_sol = 1

    board  = [-1] * n
    result = []

    print(f"\n  {YELLOW}Memulai visualisasi...{RESET}")
    time.sleep(1)

    solve(board, 0, n, delay, max_sol, result)
    show_summary(result, n)

    input(f"  {GRAY}Tekan Enter untuk keluar...{RESET}")


if __name__ == "__main__":
    main()