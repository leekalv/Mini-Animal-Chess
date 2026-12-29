# Animal Game

A two-player strategy game engine in Python, played on a 7x7 board. Each side
commands seven animal pieces with their own movement rules. Capture your
opponent's cuttlefish to win.

## Pieces
| Piece | Main move | Alternate move | Can be blocked? |
|---|---|---|---|
| Okapi | Up to 4 squares orthogonally | 1 square diagonally | Yes |
| Wombat | 1 square orthogonally | 1 square diagonally | No |
| Kinkajou | Exactly 3 squares diagonally | 1 square orthogonally | No |
| Cuttlefish | Up to 2 squares diagonally | 1 square orthogonally | Yes |

## Design
- `AnimalGame` manages the board, turns, captures, and win conditions
- Each animal inherits from a `Piece` base class and defines its own `legal_move`
- `path_blocked` checks for pieces in the way of sliding moves

## Usage
```python
from AnimalGame import AnimalGame

game = AnimalGame()
game.make_move('c1', 'f4')   # True: tangerine moves first
game.get_game_state()        # 'UNFINISHED'
```

## Tests
Run `python -m unittest -v`
