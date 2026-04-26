import copy
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


class Telecom_CSP_Solver:
    """
    Places 8 MTC signal towers on a 10x10 grid using backtracking search.
    
    Constraints:
    - no two towers share the same row or column (signal overlap)
    - no two towers can be adjacent including diagonally (interference buffer)
    - towers cannot be placed on mountain cells (terrain obstruction)
    
    Search improvements used:
    - MRV heuristic: always try the most constrained tower next
    - forward checking: prune domains after each placement
    """

    def __init__(self, mountains):
        self.grid_size = 10
        self.num_towers = 8
        self.mountains = set(mountains)


        all_cells = [
            (r, c)
            for r in range(self.grid_size)
            for c in range(self.grid_size)
        ]
        starting_domain = [c for c in all_cells if c not in self.mountains]


        self.domains = [list(starting_domain) for _ in range(self.num_towers)]



    def is_consistent(self, assignment, cell):
        """
        check if placing a tower at `cell` is safe given current assignment.
        returns True if no constraints are broken, False otherwise.
        """
        row, col = cell

        for placed_cell in assignment.values():
            p_row, p_col = placed_cell


            if row == p_row or col == p_col:
                return False


            if abs(row - p_row) <= 1 and abs(col - p_col) <= 1:
                return False


        if cell in self.mountains:
            return False

        return True


    def select_unassigned_variable(self, assignment):
        """
        MRV = Minimum Remaining Values.
        pick the unassigned tower that has the fewest valid cells left.
        dealing with the hardest tower first means we catch dead ends early
        instead of wasting time placing easier towers first.
        """
        unassigned = [i for i in range(self.num_towers) if i not in assignment]
        return min(unassigned, key=lambda i: len(self.domains[i]))


    def backtrack(self, assignment):
        """
        recursive backtracking function.
        tries to assign all 8 towers to valid cells one at a time.
        backtracks whenever a dead end is reached.
        """
  
        if len(assignment) == self.num_towers:
            return assignment
•
        tower = self.select_unassigned_variable(assignment)

        for cell in list(self.domains[tower]):

            if self.is_consistent(assignment, cell):

                assignment[tower] = cell

       
                saved = copy.deepcopy(self.domains)

                
                dead_end = False
                for other in range(self.num_towers):
                    if other in assignment:
                        continue

                    self.domains[other] = [
                        c for c in self.domains[other]
                        if self.is_consistent(assignment, c)
                    ]

                    if len(self.domains[other]) == 0:
                        dead_end = True
                        break

                if not dead_end:
                    result = self.backtrack(assignment)
                    if result is not None:
                        return result


                self.domains = saved
                del assignment[tower]


        return None


    def solve(self):
        """
        run the full CSP solver and print results.
        returns the solution dict or None if unsolvable.
        """
        print("Starting backtracking search...")
        solution = self.backtrack({})

        if solution:
            print(f"Solution found! All {self.num_towers} towers placed.\n")
            for i in range(self.num_towers):
                r, c = solution[i]
                print(f"  Tower {i + 1}: row {r}, col {c}")
        else:
            print("No solution found for this configuration.")

        return solution

    def print_grid(self, solution):
        """
        prints a simple text version of the grid to terminal.
        useful for quick checking without waiting for matplotlib.
        T = tower, M = mountain, . = empty
        """
        print()
        placed_cells = set(solution.values()) if solution else set()
        for r in range(self.grid_size):
            row_str = ""
            for c in range(self.grid_size):
                if (r, c) in self.mountains:
                    row_str += " M "
                elif (r, c) in placed_cells:
                    row_str += " T "
                else:
                    row_str += " . "
            print(row_str)
        print()

    #  Matplotlib visualisation                                             
 

    def visualise(self, solution, title="Tower Placement", filename="tower_placement.png"):
        """
        draws the final grid using matplotlib and saves it as a PNG.
        colours:
          blue  = tower (T)
          brown = mountain (M)
          light grey = empty cell
        """
        fig, ax = plt.subplots(figsize=(7, 7))

        placed_cells = set(solution.values()) if solution else set()

        for r in range(self.grid_size):
            for c in range(self.grid_size):
                cell = (r, c)

                if cell in self.mountains:
                    facecolor = "#8B6340"
                    label = "M"
                    text_color = "white"
                elif cell in placed_cells:
                    facecolor = "#1A6BB5"
                    label = "T"
                    text_color = "white"
                else:
                    facecolor = "#F0EFEA"
                    label = ""
                    text_color = "black"

           
                rect = plt.Rectangle(
                    (c, self.grid_size - 1 - r),
                    1, 1,
                    linewidth=0.5,
                    edgecolor="#BBBBBB",
                    facecolor=facecolor
                )
                ax.add_patch(rect)

        
                if label:
                    ax.text(
                        c + 0.5,
                        self.grid_size - 1 - r + 0.5,
                        label,
                        ha="center", va="center",
                        fontsize=13, fontweight="bold",
                        color=text_color
                    )

     
        ax.set_xlim(0, self.grid_size)
        ax.set_ylim(0, self.grid_size)
        ax.set_xticks(range(self.grid_size + 1))
        ax.set_yticks(range(self.grid_size + 1))
        ax.set_xticklabels(range(self.grid_size + 1))
        ax.set_yticklabels(range(self.grid_size, -1, -1))
        ax.set_title(title, fontsize=14, pad=14)

        # legend
        tower_patch    = mpatches.Patch(color="#1A6BB5", label="Tower (T)")
        mountain_patch = mpatches.Patch(color="#8B6340", label="Mountain (M)")
        empty_patch    = mpatches.Patch(color="#F0EFEA", label="Empty cell",
                                         edgecolor="#BBBBBB")
        ax.legend(
            handles=[tower_patch, mountain_patch, empty_patch],
            loc="upper right", fontsize=10, framealpha=0.9
        )

        plt.tight_layout()
        plt.savefig(filename, dpi=150)
        plt.show()
        print(f"Grid image saved as: {filename}\n")

@"@@
#  Run all three test levels                                            

if __name__ == "__main__":

    # Level 1: Coastal Region (Easy)
    print("=" * 55)
    print("LEVEL 1 - Coastal Region (Easy)")
    print("Mountains:", [(0,0), (1,1), (9,9)])
    print("=" * 55)

    mountains_1 = [(0,0), (1,1), (9,9)]
    solver1 = Telecom_CSP_Solver(mountains_1)
    solution1 = solver1.solve()
    solver1.print_grid(solution1)
    solver1.visualise(
        solution1,
        title="Level 1 - Coastal Region (Easy)",
        filename="level1_coastal.png"
    )

    # Level 2: Highlands Region (Medium)
    print("=" * 55)
    print("LEVEL 2 - Highlands Region (Medium)")
    print("Mountains:", [(2,2),(2,3),(3,2),(3,3),(7,8),(8,7),(8,8)])
    print("=" * 55)

    mountains_2 = [(2,2),(2,3),(3,2),(3,3),(7,8),(8,7),(8,8)]
    solver2 = Telecom_CSP_Solver(mountains_2)
    solution2 = solver2.solve()
    solver2.print_grid(solution2)
    solver2.visualise(
        solution2,
        title="Level 2 - Highlands Region (Medium)",
        filename="level2_highlands.png"
    )

    # Level 3: Brandberg Region (Hard)
    print("=" * 55)
    print("LEVEL 3 - Brandberg Region (Hard)")
    print("Mountains:", [(0,5),(1,5),(2,5),(3,5),(4,5),
                         (5,0),(5,1),(5,2),(5,3),(5,4)])
    print("=" * 55)

    mountains_3 = [
        (0,5),(1,5),(2,5),(3,5),(4,5),
        (5,0),(5,1),(5,2),(5,3),(5,4)
    ]
    solver3 = Telecom_CSP_Solver(mountains_3)
    solution3 = solver3.solve()
    solver3.print_grid(solution3)
    solver3.visualise(
        solution3,
        title="Level 3 - Brandberg Region (Hard)",
        filename="level3_brandberg.png"
    )
