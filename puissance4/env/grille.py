from __future__ import annotations

from random import choice

BoardState = tuple[tuple[str, ...], ...]


class Grille:
    """Représentation du plateau de jeu"""

    def __init__(self, grille_initiale: Grille | None = None) -> None:
        """Créer une grille vide, ou copier une grille existante"""
        self.width: int = 7
        self.height: int = 6
        self.empty_space: str = '.'
        self.top_row_no: int = 0
        self.sep_ligne: str = '\n'
        self.sep_colonne: str = ';'
        self.grid: list[list[str]] = [
            [self.empty_space] * self.width for _ in range(self.height)
        ]

        if grille_initiale is not None:
            self.copy_name(grille_initiale.get_name())

    def get_name(self) -> BoardState:
        """Renvoyer un tuple représentant la grille de façon unique"""
        return tuple(tuple(row) for row in self.grid)

    def get_grid(self) -> list[list[str]]:
        return self.grid

    def set_grid(self, grid: list[list[str]]) -> None:
        self.grid = grid

    def wipe(self) -> None:
        Grille.__init__(self)

    def copy_name(self, name: BoardState | str) -> None:
        """Créer la grille représentée par le nom fourni"""
        if isinstance(name, str):
            listes = name.split(self.sep_ligne)
            self.grid = [l.split(self.sep_colonne) for l in listes]
        else:
            self.grid = [list(row) for row in name]

    def copy(self, grille: Grille) -> None:
        self.set_grid([list(row) for row in grille.get_grid()])

    def show_grid(self, reverse_displayed_row_no: bool = False) -> None:
        """Afficher la grille"""
        sep = ' '
        print()
        for row_no, row in enumerate(self.grid):
            displayed_row_no = row_no
            if reverse_displayed_row_no:
                displayed_row_no = self.height - row_no
            print(str(displayed_row_no) + '|' + sep.join(row))
        print('  ' + sep.join('-' for _ in range(self.width)))
        print('  ' + sep.join(chr(i + 65) for i in range(self.width)))
        print()
        return

    def drop(self, disc: str, col: int) -> bool:
        """Placer un jeton dans la colonne"""
        ce_coup_est_possible = False
        for row in reversed(self.grid):
            if row[col] == self.empty_space:
                row[col] = disc
                ce_coup_est_possible = True
                break
        return ce_coup_est_possible

    def check_victory(self) -> bool:
        """Vérifier si quatre jetons consécutifs du même joueur sont alignés"""
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.grid[y][x] != self.empty_space:
                    # Alignement indépendant de y
                    if self.is_far_from_right(x):
                        # Alignement horizontal, le noeud (x,y) étant le plus à gauche
                        if all(
                            self.grid[y][x] == self.grid[y][x + i + 1] for i in range(3)
                        ):
                            return True
                    # Alignements qui dépendent de y
                    if self.is_far_from_bottom(y):
                        # Alignement vertical, le noeud (x,y) étant le plus haut
                        if all(
                            self.grid[y][x] == self.grid[y + i + 1][x] for i in range(3)
                        ):
                            return True
                        # Alignement diagonal, le noeud (x,y) étant le plus haut et à gauche
                        if self.is_far_from_right(x) and all(
                            self.grid[y][x] == self.grid[y + i + 1][x + i + 1]
                            for i in range(3)
                        ):
                            return True
                        # Alignement diagonal, le noeud (x,y) étant le plus haut et à droite
                        if self.is_far_from_left(x) and all(
                            self.grid[y][x] == self.grid[y + i + 1][x - i - 1]
                            for i in range(3)
                        ):
                            return True
        return False

    def look_for_allowed_steps(self) -> list[int]:
        """Renvoyer la liste des coups autorisés"""
        return [
            x
            for x in range(self.width)
            if self.grid[self.top_row_no][x] == self.empty_space
        ]

    def get_random_allowed_step(self) -> int:
        """Renvoyer un coups au hasard parmi ceux autorisés"""
        return choice(self.look_for_allowed_steps())

    def get_num_steps(self) -> int:
        return sum(
            [
                self.grid[y][x] != self.empty_space
                for y in range(self.height)
                for x in range(self.width)
            ],
        )

    def is_empty_space(self, x: int, y: int) -> bool:
        return bool(self.grid[y][x] == self.empty_space)

    def is_above_occupied_space(self, x: int, y: int) -> bool:
        return self.is_at_bottom(y) or not (self.is_empty_space(x, y + 1))

    def is_playable(self, x: int, y: int) -> bool:
        return self.is_empty_space(x, y) and self.is_above_occupied_space(x, y)

    def play_if_possible(self, x: int, y: int) -> int | None:
        my_play = None
        if self.is_playable(x, y):
            my_play = x
        return my_play

    def is_at_bottom(self, y: int) -> bool:
        return bool(y == self.height - 1)

    @staticmethod
    def is_at_top(y: int) -> bool:
        return bool(y == 0)

    def is_very_far_from_bottom(self, y: int) -> bool:
        return self.is_far_from_bottom(y, cushion=-1)

    def is_far_from_bottom(self, y: int, cushion: int = 0) -> bool:
        return bool(y < self.height - 3 + cushion)

    def is_quite_far_from_bottom(self, y: int) -> bool:
        return self.is_far_from_bottom(y, cushion=1)

    @staticmethod
    def is_far_from_top(y: int) -> bool:
        return bool(y > 2)

    def is_far_from_right(self, x: int) -> bool:
        return bool(x < self.width - 3)

    @staticmethod
    def is_far_from_left(x: int) -> bool:
        return bool(x > 2)
