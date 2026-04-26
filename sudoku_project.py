
import tkinter as tk
from tkinter import messagebox
import copy
import time

PUZZLES = {
    "Easy": [
        # Easy Puzzle 1
        [
            [0, 7, 0, 3, 5, 0, 8, 0, 0],
            [0, 3, 8, 7, 1, 4, 0, 6, 9],
            [6, 4, 5, 0, 0, 0, 7, 1, 3],
            [5, 8, 0, 1, 0, 0, 4, 0, 0],
            [0, 0, 2, 0, 0, 9, 3, 0, 7],
            [3, 9, 0, 4, 7, 8, 2, 5, 0],
            [9, 5, 0, 2, 4, 0, 0, 0, 0],
            [0, 6, 0, 8, 9, 5, 0, 0, 2],
            [8, 2, 0, 6, 3, 7, 0, 0, 5],
        ],
        # Easy Puzzle 2
        [
            [0, 7, 1, 0, 8, 0, 0, 3, 0],
            [3, 0, 9, 6, 5, 7, 0, 1, 0],
            [0, 0, 2, 0, 1, 9, 6, 8, 0],
            [0, 6, 0, 2, 3, 5, 8, 0, 1],
            [0, 2, 3, 0, 9, 0, 7, 5, 0],
            [0, 0, 8, 0, 0, 6, 3, 9, 2],
            [8, 0, 6, 0, 0, 3, 0, 2, 5],
            [7, 3, 5, 0, 0, 4, 9, 0, 0],
            [2, 9, 4, 5, 0, 8, 0, 7, 3],
        ],
        # Easy Puzzle 3
        [
            [7, 6, 1, 9, 3, 4, 0, 0, 2],
            [5, 0, 0, 8, 2, 1, 0, 6, 0],
            [0, 0, 2, 6, 7, 0, 0, 1, 4],
            [0, 1, 0, 3, 0, 6, 0, 0, 0],
            [9, 3, 0, 0, 0, 7, 0, 8, 5],
            [0, 5, 7, 2, 8, 9, 0, 3, 0],
            [0, 2, 9, 5, 0, 8, 4, 0, 0],
            [0, 0, 5, 7, 9, 3, 0, 2, 6],
            [6, 7, 3, 4, 0, 2, 0, 9, 0],
        ],
        # Easy Puzzle 4
        [
            [1, 0, 0, 0, 0, 0, 3, 5, 6],
            [9, 0, 0, 4, 3, 5, 1, 2, 0],
            [0, 0, 0, 1, 2, 0, 0, 0, 4],
            [8, 2, 7, 3, 6, 0, 0, 0, 1],
            [0, 0, 1, 0, 5, 0, 0, 6, 0],
            [0, 3, 6, 0, 1, 9, 8, 4, 0],
            [0, 5, 4, 2, 9, 3, 6, 0, 8],
            [0, 0, 9, 6, 8, 7, 4, 3, 0],
            [6, 8, 3, 5, 4, 0, 2, 7, 9],
        ],
    ],

    "Medium": [
        # Medium Puzzle 1
        [
            [2, 7, 3, 0, 0, 0, 0, 8, 5],
            [0, 0, 1, 8, 0, 0, 0, 7, 0],
            [5, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 8, 9, 0, 4, 0],
            [0, 0, 8, 0, 6, 5, 0, 3, 7],
            [4, 0, 7, 0, 0, 2, 8, 5, 0],
            [3, 5, 0, 0, 7, 0, 0, 2, 4],
            [0, 0, 0, 0, 0, 0, 7, 0, 0],
            [7, 0, 0, 9, 0, 3, 0, 6, 8],
        ],
        # Medium Puzzle 2
        [
            [3, 5, 6, 0, 8, 0, 9, 0, 1],
            [2, 0, 0, 1, 0, 3, 7, 5, 6],
            [9, 1, 7, 0, 0, 0, 0, 0, 8],
            [4, 8, 0, 6, 0, 0, 3, 0, 0],
            [0, 0, 0, 8, 3, 0, 1, 0, 0],
            [0, 3, 0, 0, 0, 2, 6, 8, 5],
            [5, 6, 4, 0, 0, 9, 8, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 4, 0, 0, 0, 0, 7],
        ],
        # Medium Puzzle 3
        [
            [9, 6, 2, 0, 4, 0, 0, 7, 0],
            [7, 0, 0, 1, 0, 0, 0, 2, 0],
            [3, 5, 1, 8, 0, 2, 9, 6, 4],
            [0, 0, 3, 7, 8, 4, 0, 1, 0],
            [8, 1, 0, 0, 0, 6, 0, 0, 7],
            [0, 0, 7, 0, 0, 5, 0, 8, 2],
            [0, 0, 0, 9, 0, 0, 0, 4, 0],
            [4, 0, 0, 0, 0, 0, 0, 0, 5],
            [0, 7, 5, 0, 0, 0, 0, 0, 0],
        ],
        # Medium Puzzle 4
        [
            [5, 0, 0, 0, 0, 0, 7, 8, 0],
            [0, 0, 0, 8, 0, 0, 0, 1, 0],
            [0, 3, 7, 0, 1, 0, 9, 0, 0],
            [0, 0, 0, 1, 0, 0, 6, 0, 8],
            [9, 8, 0, 3, 2, 6, 0, 0, 0],
            [0, 0, 3, 0, 0, 0, 0, 9, 0],
            [3, 0, 0, 0, 6, 4, 0, 5, 9],
            [0, 7, 9, 2, 5, 0, 3, 4, 0],
            [6, 0, 4, 9, 3, 0, 0, 2, 0],
        ],
    ],

    "Hard": [
        # Hard Puzzle 1
        [
            [7, 0, 0, 0, 0, 5, 0, 0, 0],
            [0, 0, 0, 1, 0, 4, 6, 5, 0],
            [0, 0, 0, 0, 6, 0, 3, 0, 1],
            [3, 0, 6, 4, 0, 0, 0, 0, 0],
            [0, 0, 4, 8, 0, 0, 1, 0, 9],
            [9, 0, 0, 0, 7, 0, 4, 6, 0],
            [0, 0, 0, 0, 0, 3, 0, 0, 2],
            [5, 0, 0, 0, 0, 0, 9, 0, 0],
            [0, 0, 8, 0, 4, 0, 5, 0, 0],
        ],
        # Hard Puzzle 2
        [
            [0, 0, 9, 0, 0, 0, 3, 0, 0],
            [0, 0, 1, 0, 0, 4, 9, 6, 0],
            [0, 6, 0, 0, 8, 0, 0, 0, 4],
            [8, 0, 6, 4, 5, 3, 0, 9, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0],
            [5, 0, 0, 0, 6, 0, 0, 3, 0],
            [6, 0, 2, 0, 4, 0, 0, 0, 0],
            [0, 0, 3, 5, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 2, 0, 0, 0, 0],
        ],
        # Hard Puzzle 3
        [
            [8, 0, 0, 0, 0, 0, 0, 0, 3],
            [0, 0, 3, 0, 0, 4, 7, 0, 0],
            [0, 0, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 5, 8, 0, 9, 7, 0],
            [3, 0, 0, 0, 0, 0, 8, 5, 1],
            [0, 0, 5, 0, 0, 0, 0, 0, 4],
            [9, 0, 0, 0, 0, 7, 0, 0, 0],
            [0, 0, 0, 4, 0, 6, 2, 0, 0],
            [0, 0, 0, 8, 0, 0, 6, 4, 9],
        ],
        # Hard Puzzle 4
        [
            [5, 7, 9, 0, 0, 2, 8, 0, 0],
            [2, 0, 0, 8, 0, 0, 7, 0, 9],
            [0, 0, 8, 0, 0, 0, 2, 6, 0],
            [0, 0, 7, 0, 0, 0, 0, 0, 6],
            [0, 5, 4, 0, 9, 6, 0, 0, 0],
            [0, 1, 0, 0, 7, 0, 0, 0, 0],
            [0, 6, 0, 7, 2, 0, 4, 0, 0],
            [0, 0, 3, 6, 0, 0, 0, 0, 7],
            [0, 2, 0, 4, 0, 0, 6, 0, 0],
        ],
    ],
}
# CSP CORE LOGIC
def fetch_neighbors(row, col):
    neighbors = set()

    # Add all cells in the same row
    for idx in range(9):
        neighbors.add((row, idx))

    # Add all cells in the same column
    for idx in range(9):
        neighbors.add((idx, col))

    # Add all cells in the same 3×3 box
    box_row_start = (row // 3) * 3
    box_col_start = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            neighbors.add((box_row_start + i, box_col_start + j))

    # Exclude the cell itself
    neighbors.discard((row, col))
    return neighbors


def setup_domains(puzzle):
   
    domains = {}
    for r in range(9):
        for c in range(9):
            if puzzle[r][c] == 0:
                domains[(r, c)] = set(range(1, 10))   # empty cell: full domain
            else:
                domains[(r, c)] = {puzzle[r][c]}       # given cell: fixed value
    return domains


def revise_arc(domains, cell_i, cell_j):
  
    domain_changed = False

    for x in set(domains[cell_i]):           
        if not any(x != y for y in domains[cell_j]):
            domains[cell_i].remove(x)
            domain_changed = True

    return domain_changed


def apply_ac3(domains):
    # Initialize queue with every arc in the CSP
    arc_queue = []
    for cell in domains:
        for neighbor in fetch_neighbors(*cell):
            arc_queue.append((cell, neighbor))

    while arc_queue:
        cell_i, cell_j = arc_queue.pop(0)

        if revise_arc(domains, cell_i, cell_j):
            if len(domains[cell_i]) == 0:
                return False
            for neighbor_k in fetch_neighbors(*cell_i):
                if neighbor_k != cell_j:
                    arc_queue.append((neighbor_k, cell_i))

    return True


def pick_unassigned_mrv(domains):

    unassigned = [cell for cell, domain in domains.items() if len(domain) > 1]

    if not unassigned:
        return None   
    mrv_cell = min(unassigned, key=lambda cell: len(domains[cell]))
    return mrv_cell


def is_value_consistent(domains, variable, value):

    for neighbor in fetch_neighbors(*variable):
        if len(domains[neighbor]) == 1 and value in domains[neighbor]:
            return False  
    return True


def do_forward_checking(domains, variable, value):
  
    updated_domains = copy.deepcopy(domains)
    updated_domains[variable] = {value}   
    for neighbor in fetch_neighbors(*variable):
        if value in updated_domains[neighbor]:
            updated_domains[neighbor].remove(value)
            if len(updated_domains[neighbor]) == 0:
                return None 

    return updated_domains


def run_backtracking(domains):
  
    variable = pick_unassigned_mrv(domains)

    if variable is None:
        return domains  
    for value in list(domains[variable]):
        if is_value_consistent(domains, variable, value):
            # Apply forward checking
            new_domains = do_forward_checking(domains, variable, value)

            if new_domains is not None:
                result = run_backtracking(new_domains)
                if result is not None:
                    return result  

    return None 


def solve_with_ac3(puzzle):
   
    domains = setup_domains(puzzle)

    if not apply_ac3(domains):
        return None  

   
    if all(len(d) == 1 for d in domains.values()):
        return domains  
    return run_backtracking(domains)


def solve_with_backtracking(puzzle):
    domains = setup_domains(puzzle)
    return run_backtracking(domains)


def domains_to_grid(domains):
    grid = [[0] * 9 for _ in range(9)]
    for (r, c), domain in domains.items():
        grid[r][c] = list(domain)[0]
    return grid
# TKINTER GUI
class SudokuGUI:

    def __init__(self, root):
      
        self.root = root
        self.root.title("Sudoku Solver – AL-2002")
        self.root.resizable(False, False)

      
        self.selected_difficulty = tk.StringVar(value="Easy")
        self.selected_puzzle_num = tk.IntVar(value=1)
        self.selected_algorithm  = tk.StringVar(value="AC-3")
        self.current_puzzle  = None   # original puzzle (2D list)
        self.solution_grid   = None   # cached solution (2D list)
        self.cells = {}               # maps (row, col) -> tk.Entry widget

        self._build_gui()
        self._load_puzzle()


    def _build_gui(self):
    
        top_frame = tk.Frame(self.root, pady=5)
        top_frame.grid(row=0, column=0, columnspan=2, sticky="w", padx=10)

        tk.Label(top_frame, text="Level:", font=("Arial", 10, "bold")).pack(side="left")
        for difficulty in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(
                top_frame,
                text=difficulty,
                variable=self.selected_difficulty,
                value=difficulty,
                command=self._load_puzzle
            ).pack(side="left", padx=5)

        board_frame = tk.Frame(self.root, bd=3, relief="solid")
        board_frame.grid(row=1, column=0, padx=10, pady=5)
        self._build_board(board_frame)

        ctrl_frame = tk.Frame(self.root, padx=10, pady=5)
        ctrl_frame.grid(row=1, column=1, sticky="n")
        self._build_controls(ctrl_frame)

        self.time_label = tk.Label(self.root, text="Time: --", font=("Arial", 10))
        self.time_label.grid(row=2, column=0, columnspan=2, sticky="w", padx=15, pady=5)

    def _build_board(self, parent):
       
        for r in range(9):
            for c in range(9):
                # Thicker borders mark 3×3 box boundaries
                top    = 3 if r % 3 == 0 else 1
                left   = 3 if c % 3 == 0 else 1
                bottom = 3 if r == 8    else 0
                right  = 3 if c == 8    else 0

                frame = tk.Frame(
                    parent,
                    borderwidth=0,
                    highlightbackground="black",
                    highlightthickness=0
                )
                frame.grid(row=r, column=c, padx=(left, right), pady=(top, bottom))

                entry = tk.Entry(
                    frame, width=2, font=("Arial", 16),
                    justify="center", bd=1, relief="solid"
                )
                entry.pack()
                self.cells[(r, c)] = entry

    def _build_controls(self, parent):
        # Action buttons
        tk.Button(parent, text="Reset", width=12, command=self._load_puzzle).pack(pady=5)
        tk.Button(parent, text="Solve", width=12, command=self._solve).pack(pady=5)
        tk.Button(parent, text="Hint",  width=12, command=self._give_hint).pack(pady=5)

        # Algorithm selector
        tk.Label(parent, text="Algorithms:", font=("Arial", 10, "bold")).pack(pady=(15, 2))
        for algo in ["AC-3", "Backtracking"]:
            tk.Radiobutton(
                parent,
                text=algo,
                variable=self.selected_algorithm,
                value=algo
            ).pack(anchor="w")

        # Puzzle number selector
        tk.Label(parent, text="Choose Puzzle:", font=("Arial", 10, "bold")).pack(pady=(15, 2))
        for i in range(1, 5):
            tk.Radiobutton(
                parent,
                text=f"Puzzle {i}",
                variable=self.selected_puzzle_num,
                value=i,
                command=self._load_puzzle
            ).pack(anchor="w")

    #  Puzzle Management 

    def _load_puzzle(self):
        difficulty   = self.selected_difficulty.get()
        puzzle_index = self.selected_puzzle_num.get() - 1   # 0-based index
        self.current_puzzle = copy.deepcopy(PUZZLES[difficulty][puzzle_index])
        self.solution_grid  = None
        self.time_label.config(text="Time: --")
        self._draw_grid(self.current_puzzle)

    def _draw_grid(self, grid, highlight=None):

        for r in range(9):
            for c in range(9):
                entry = self.cells[(r, c)]
                entry.config(state="normal", fg="black", bg="white")
                entry.delete(0, tk.END)

                value = grid[r][c]
                if value != 0:
                    entry.insert(0, str(value))
                    if self.current_puzzle[r][c] != 0:
                        entry.config(
                            state="disabled",
                            disabledforeground="black",
                            disabledbackground="#e8e8e8"
                        )
                if highlight and (r, c) == highlight:
                    entry.config(bg="#aee8f5")

    def _get_current_board(self):
        grid = [[0] * 9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                raw_value = self.cells[(r, c)].get().strip()
                if raw_value.isdigit() and 1 <= int(raw_value) <= 9:
                    grid[r][c] = int(raw_value)
        return grid

    #Solving & Hint Logic

    def _compute_solution(self):
      
        if self.solution_grid:
            return True  

        algorithm = self.selected_algorithm.get()
        start_time = time.time()

        if algorithm == "AC-3":
            result_domains = solve_with_ac3(self.current_puzzle)
        else:
            result_domains = solve_with_backtracking(self.current_puzzle)

        elapsed_time = time.time() - start_time
        self.time_label.config(text=f"Time: {elapsed_time:.4f} seconds")

        if result_domains is None:
            messagebox.showerror("Error", "No solution found for this puzzle!")
            return False

        self.solution_grid = domains_to_grid(result_domains)
        return True

    def _solve(self):

        if not self._compute_solution():
            return
        self._draw_grid(self.solution_grid)

    def _give_hint(self):
      
        if not self._compute_solution():
            return

        current_board = self._get_current_board()
        for r in range(9):
            for c in range(9):
                if current_board[r][c] == 0:
                    current_board[r][c] = self.solution_grid[r][c]
                    self._draw_grid(current_board, highlight=(r, c))
                    return   # reveal only one cell per hint click

        messagebox.showinfo("Hint", "The board is already complete!")
# MAIN ENTRY POINT
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
