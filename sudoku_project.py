import tkinter as tk
from tkinter import messagebox
import copy
import time

PUZZLES = {
    "Easy": [
        # Easy Puzzle 1
        [
            [0,7,0,3,5,0,8,0,0],
            [0,3,8,7,1,4,0,6,9],
            [6,4,5,0,0,0,7,1,3],
            [5,8,0,1,0,0,4,0,0],
            [0,0,2,0,0,9,3,0,7],
            [3,9,0,4,7,8,2,5,0],
            [9,5,0,2,4,0,0,0,0],
            [0,6,0,8,9,5,0,0,2],
            [8,2,0,6,3,7,0,0,5],
        ],
        # Easy Puzzle 2
        [
            [0,7,1,0,8,0,0,3,0],
            [3,0,9,6,5,7,0,1,0],
            [0,0,2,0,1,9,6,8,0],
            [0,6,0,2,3,5,8,0,1],
            [0,2,3,0,9,0,7,5,0],
            [0,0,8,0,0,6,3,9,2],
            [8,0,6,0,0,3,0,2,5],
            [7,3,5,0,0,4,9,0,0],
            [2,9,4,5,0,8,0,7,3],
        ],
        # Easy Puzzle 3
        [
            [7,6,1,9,3,4,0,0,2],
            [5,0,0,8,2,1,0,6,0],
            [0,0,2,6,7,0,0,1,4],
            [0,1,0,3,0,6,0,0,0],
            [9,3,0,0,0,7,0,8,5],
            [0,5,7,2,8,9,0,3,0],
            [0,2,9,5,0,8,4,0,0],
            [0,0,5,7,9,3,0,2,6],
            [6,7,3,4,0,2,0,9,0],
        ],
        # Easy Puzzle 4
        [
            [1,0,0,0,0,0,3,5,6],
            [9,0,0,4,3,5,1,2,0],
            [0,0,0,1,2,0,0,0,4],
            [8,2,7,3,6,0,0,0,1],
            [0,0,1,0,5,0,0,6,0],
            [0,3,6,0,1,9,8,4,0],
            [0,5,4,2,9,3,6,0,8],
            [0,0,9,6,8,7,4,3,0],
            [6,8,3,5,4,0,2,7,9],
        ],
    ],
    "Medium": [
        # Medium Puzzle 1
        [
            [2,7,3,0,0,0,0,8,5],
            [0,0,1,8,0,0,0,7,0],
            [5,0,0,0,0,0,0,0,1],
            [0,0,0,0,8,9,0,4,0],
            [0,0,8,0,6,5,0,3,7],
            [4,0,7,0,0,2,8,5,0],
            [3,5,0,0,7,0,0,2,4],
            [0,0,0,0,0,0,7,0,0],
            [7,0,0,9,0,3,0,6,8],
        ],
        # Medium Puzzle 2
        [
            [3,5,6,0,8,0,9,0,1],
            [2,0,0,1,0,3,7,5,6],
            [9,1,7,0,0,0,0,0,8],
            [4,8,0,6,0,0,3,0,0],
            [0,0,0,8,3,0,1,0,0],
            [0,3,0,0,0,2,6,8,5],
            [5,6,4,0,0,9,8,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,4,0,0,0,0,7],
        ],
        # Medium Puzzle 3
        [
            [9,6,2,0,4,0,0,7,0],
            [7,0,0,1,0,0,0,2,0],
            [3,5,1,8,0,2,9,6,4],
            [0,0,3,7,8,4,0,1,0],
            [8,1,0,0,0,6,0,0,7],
            [0,0,7,0,0,5,0,8,2],
            [0,0,0,9,0,0,0,4,0],
            [4,0,0,0,0,0,0,0,5],
            [0,7,5,0,0,0,0,0,0],
        ],
        # Medium Puzzle 4
        [
            [5,0,0,0,0,0,7,8,0],
            [0,0,0,8,0,0,0,1,0],
            [0,3,7,0,1,0,9,0,0],
            [0,0,0,1,0,0,6,0,8],
            [9,8,0,3,2,6,0,0,0],
            [0,0,3,0,0,0,0,9,0],
            [3,0,0,0,6,4,0,5,9],
            [0,7,9,2,5,0,3,4,0],
            [6,0,4,9,3,0,0,2,0],
        ],
    ],
    "Hard": [
        # Hard Puzzle 1
        [
            [7,0,0,0,0,5,0,0,0],
            [0,0,0,1,0,4,6,5,0],
            [0,0,0,0,6,0,3,0,1],
            [3,0,6,4,0,0,0,0,0],
            [0,0,4,8,0,0,1,0,9],
            [9,0,0,0,7,0,4,6,0],
            [0,0,0,0,0,3,0,0,2],
            [5,0,0,0,0,0,9,0,0],
            [0,0,8,0,4,0,5,0,0],
        ],
        # Hard Puzzle 2
        [
            [0,0,9,0,0,0,3,0,0],
            [0,0,1,0,0,4,9,6,0],
            [0,6,0,0,8,0,0,0,4],
            [8,0,6,4,5,3,0,9,0],
            [0,0,0,0,0,0,0,8,0],
            [5,0,0,0,6,0,0,3,0],
            [6,0,2,0,4,0,0,0,0],
            [0,0,3,5,0,0,0,0,0],
            [0,0,0,0,2,0,0,0,0],
        ],
        # Hard Puzzle 3
        [
            [8,0,0,0,0,0,0,0,3],
            [0,0,3,0,0,4,7,0,0],
            [0,0,2,0,0,0,0,0,0],
            [0,0,1,5,8,0,9,7,0],
            [3,0,0,0,0,0,8,5,1],
            [0,0,5,0,0,0,0,0,4],
            [9,0,0,0,0,7,0,0,0],
            [0,0,0,4,0,6,2,0,0],
            [0,0,0,8,0,0,6,4,9],
        ],
        # Hard Puzzle 4
        [
            [5,7,9,0,0,2,8,0,0],
            [2,0,0,8,0,0,7,0,9],
            [0,0,8,0,0,0,2,6,0],
            [0,0,7,0,0,0,0,0,6],
            [0,5,4,0,9,6,0,0,0],
            [0,1,0,0,7,0,0,0,0],
            [0,6,0,7,2,0,4,0,0],
            [0,0,3,6,0,0,0,0,7],
            [0,2,0,4,0,0,6,0,0],
        ],
    ],
}

# CSP CORE LOGIC (same semantics as original code)

def fetch_neighbors(r, c):
    """Returns all neighbor cells of (r,c) — same row, column, and 3x3 box."""
    neigh = set()
    for idx in range(9):
        neigh.add((r, idx))
        neigh.add((idx, c))
    box_r = (r // 3) * 3
    box_c = (c // 3) * 3
    for i in range(3):
        for j in range(3):
            neigh.add((box_r + i, box_c + j))
    neigh.remove((r, c))
    return neigh


def setup_domains(puzzle):
    """Initialize domains: fixed cells get singleton, empty cells get {1..9}."""
    doms = {}
    for r in range(9):
        for c in range(9):
            if puzzle[r][c] == 0:
                doms[(r, c)] = set(range(1, 10))
            else:
                doms[(r, c)] = {puzzle[r][c]}
    return doms


def revise_arc(doms, a, b):
    """Revise domain of a with respect to b. Returns True if domain changed."""
    changed_flag = False
    for v in set(doms[a]):
        if all(v == other for other in doms[b]):
            doms[a].remove(v)
            changed_flag = True
    return changed_flag


def apply_ac3(doms):
    """Apply AC-3 algorithm to reduce domains. Returns False if inconsistency found."""
    arc_queue = [(a, b) for a in doms for b in fetch_neighbors(*a)]
    while arc_queue:
        a, b = arc_queue.pop(0)
        if revise_arc(doms, a, b):
            if len(doms[a]) == 0:
                return False
            for k in fetch_neighbors(*a):
                if k != b:
                    arc_queue.append((k, a))
    return True


def check_valid(doms, variable, val):
    """Check if assigning val to variable is consistent with neighbors."""
    for neigh in fetch_neighbors(*variable):
        if len(doms[neigh]) == 1 and val in doms[neigh]:
            return False
    return True


def do_forward(doms, variable, val):
    """Forward checking: assign val, remove from neighbors, return new domains or None."""
    temp = copy.deepcopy(doms)
    temp[variable] = {val}
    for neigh in fetch_neighbors(*variable):
        if val in temp[neigh]:
            temp[neigh].remove(val)
            if len(temp[neigh]) == 0:
                return None
    return temp


def pick_unassigned(doms):
    """Select the next unassigned variable (domain size > 1)."""
    for variable in doms:
        if len(doms[variable]) > 1:
            return variable
    return None


def run_backtrack(doms):
    """Recursive backtracking search. Returns solved domains or None."""
    variable = pick_unassigned(doms)
    if variable is None:
        return doms
    for val in doms[variable]:
        if check_valid(doms, variable, val):
            new_doms = do_forward(doms, variable, val)
            if new_doms:
                result = run_backtrack(new_doms)
                if result:
                    return result
    return None


def solve_with_ac3(puzzle):
    """Solve puzzle using AC-3 only. Returns solved grid or None."""
    doms = setup_domains(puzzle)
    if not apply_ac3(doms):
        return None
    solved = {cell: list(d)[0] for cell, d in doms.items() if len(d) == 1}
    if len(solved) == 81:
        return doms
    return run_backtrack(doms)


def solve_with_backtracking(puzzle):
    """Solve puzzle using Backtracking only. Returns solved domains or None."""
    doms = setup_domains(puzzle)
    return run_backtrack(doms)


def domains_to_grid(doms):
    """Convert solved domains dict back to 9x9 grid."""
    grid = [[0]*9 for _ in range(9)]
    for (r, c), d in doms.items():
        grid[r][c] = list(d)[0]
    return grid

# TKINTER GUI

class SudokuGUI:
    """Main Sudoku GUI Application using Tkinter."""

    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver - AL-2002")
        self.root.resizable(False, False)

        # State variables
        self.selected_difficulty = tk.StringVar(value="Easy")
        self.selected_puzzle_num = tk.IntVar(value=1)
        self.selected_algorithm = tk.StringVar(value="AC-3")
        self.current_puzzle = None
        self.solution_grid = None
        self.cells = {}

        self._build_gui()
        self._load_puzzle()

    def _build_gui(self):
        """Build the complete GUI layout."""
        # Top frame: difficulty
        top_frame = tk.Frame(self.root, pady=5)
        top_frame.grid(row=0, column=0, columnspan=2, sticky="w", padx=10)

        tk.Label(top_frame, text="Level:", font=("Arial", 10, "bold")).pack(side="left")
        for diff in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(
                top_frame, text=diff, variable=self.selected_difficulty,
                value=diff, command=self._load_puzzle
            ).pack(side="left", padx=5)

        # Board frame (left)
        board_frame = tk.Frame(self.root, bd=3, relief="solid")
        board_frame.grid(row=1, column=0, padx=10, pady=5)
        self._build_board(board_frame)

        # Control panel (right)
        ctrl_frame = tk.Frame(self.root, padx=10, pady=5)
        ctrl_frame.grid(row=1, column=1, sticky="n")
        self._build_controls(ctrl_frame)

        # Time label (bottom)
        self.time_label = tk.Label(self.root, text="Time: --", font=("Arial", 10))
        self.time_label.grid(row=2, column=0, columnspan=2, sticky="w", padx=15, pady=5)

    def _build_board(self, parent):
        """Build the 9x9 Sudoku grid with proper 3x3 box borders."""
        for r in range(9):
            for c in range(9):
                # Determine border thickness for 3x3 box separation
                top    = 3 if r % 3 == 0 else 1
                left   = 3 if c % 3 == 0 else 1
                bottom = 3 if r == 8 else 0
                right  = 3 if c == 8 else 0

                frame = tk.Frame(
                    parent,
                    borderwidth=0,
                    highlightbackground="black",
                    highlightthickness=0
                )
                frame.grid(row=r, column=c,
                           padx=(left, right), pady=(top, bottom))

                entry = tk.Entry(
                    frame, width=2, font=("Arial", 16), justify="center",
                    bd=1, relief="solid"
                )
                entry.pack()
                self.cells[(r, c)] = entry

    def _build_controls(self, parent):
        """Build right-side control panel."""
        # Reset and Solve buttons
        tk.Button(parent, text="Reset", width=12, command=self._load_puzzle).pack(pady=5)
        tk.Button(parent, text="Solve", width=12, command=self._solve).pack(pady=5)
        tk.Button(parent, text="Hint", width=12, command=self._give_hint).pack(pady=5)

        tk.Label(parent, text="Algorithms:", font=("Arial", 10, "bold")).pack(pady=(15, 2))
        for algo in ["AC-3", "Backtracking"]:
            tk.Radiobutton(
                parent, text=algo, variable=self.selected_algorithm, value=algo
            ).pack(anchor="w")

        tk.Label(parent, text="Choose Puzzle:", font=("Arial", 10, "bold")).pack(pady=(15, 2))
        for i in range(1, 5):
            tk.Radiobutton(
                parent, text=f"Puzzle {i}", variable=self.selected_puzzle_num,
                value=i, command=self._load_puzzle
            ).pack(anchor="w")

    def _load_puzzle(self):
        """Load selected puzzle into the grid."""
        diff = self.selected_difficulty.get()
        num  = self.selected_puzzle_num.get() - 1
        self.current_puzzle = copy.deepcopy(PUZZLES[diff][num])
        self.solution_grid  = None
        self.time_label.config(text="Time: --")
        self._draw_grid(self.current_puzzle)

    def _draw_grid(self, grid, highlight=None):
        """Draw the given 9x9 grid into cells. highlight=(r,c) shown in blue."""
        for r in range(9):
            for c in range(9):
                entry = self.cells[(r, c)]
                entry.config(state="normal", fg="black", bg="white")
                entry.delete(0, tk.END)

                val = grid[r][c]
                if val != 0:
                    entry.insert(0, str(val))
                    # Original puzzle values are non-editable and gray
                    if self.current_puzzle[r][c] != 0:
                        entry.config(state="disabled", disabledforeground="black",
                                     disabledbackground="#e8e8e8")

                if highlight and (r, c) == highlight:
                    entry.config(bg="#aee8f5")

    def _get_current_board(self):
        """Read current values from GUI cells into a 9x9 grid."""
        grid = [[0]*9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                val = self.cells[(r, c)].get().strip()
                if val.isdigit() and 1 <= int(val) <= 9:
                    grid[r][c] = int(val)
        return grid

    def _compute_solution(self):
        """Compute and cache solution using selected algorithm. Returns True if solved."""
        if self.solution_grid:
            return True

        algo = self.selected_algorithm.get()
        start_time = time.time()

        if algo == "AC-3":
            result_doms = solve_with_ac3(self.current_puzzle)
        else:
            result_doms = solve_with_backtracking(self.current_puzzle)

        elapsed = time.time() - start_time
        self.time_label.config(text=f"Time: {elapsed:.4f} seconds")

        if result_doms is None:
            messagebox.showerror("Error", "No solution found!")
            return False

        self.solution_grid = domains_to_grid(result_doms)
        return True

    def _solve(self):
        """Solve button handler: compute and display full solution."""
        if not self._compute_solution():
            return
        self._draw_grid(self.solution_grid)

    def _give_hint(self):
        """Hint button handler: reveal one correct empty cell."""
        if not self._compute_solution():
            return

        current_board = self._get_current_board()

        # Find first empty or wrong cell and fill it from solution
        for r in range(9):
            for c in range(9):
                if current_board[r][c] == 0:
                    current_board[r][c] = self.solution_grid[r][c]
                    self._draw_grid(current_board, highlight=(r, c))
                    return

        messagebox.showinfo("Hint", "Board is already complete!")


# MAIN ENTRY POINT
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
