import unittest
from AnimalGame import AnimalGame, Okapi, Wombat, Kinkajou, Cuttlefish

class TestAnimalGame(unittest.TestCase):

    def test_sliding_pieces_valid_distances(self):
        """Test that sliding pieces (okapi and cuttlefish) can move any distance up to their max"""
        game = AnimalGame()

        # Okapi has max 4, test moving 1, 2, 3, 4 squares
        self.assertTrue(game.make_move('a1', 'a2'))
        game.make_move('a7', 'a6')
        self.assertTrue(game.make_move('a2', 'a4'))
        game.make_move('a6', 'a5')
        self.assertTrue(game.make_move('a4', 'e4'))
        game.make_move('g7', 'g6')
        self.assertTrue(game.make_move('e4', 'b4'))
        game.make_move('g6', 'g7')

        # Okapi cannot move 5 squares, has a max of 4
        self.assertFalse(game.make_move('g1', 'g6'))

        # Cuttlefish has max distance 2, test moving 1 and 2 squares
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('d1', 'e2'))    # 1 square diagonal
        game2.make_move('d7', 'd6')
        self.assertTrue(game2.make_move('e2', 'g4'))    # 2 squares diagonal
        game2.make_move('d6', 'd5')

        # Cuttlefish cannot move 3 squares, has a max distance of 2
        self.assertFalse(game2.make_move('g4', 'd1'))

    def test_jumping_pieces_exact_distances(self):
        """Test that jumping pieces (kinkajou and wombat) must move exact distance and cannot move less than  full range"""
        game = AnimalGame()

        # Kinkajou jump 3 squares diagonally
        self.assertTrue(game.make_move('c1', 'f4'))
        game.make_move('c7', 'c6')

        # Kinkajou cannot jump 2 squares
        self.assertFalse(game.make_move('f4', 'd2'))

        # Kinkajou cannot jump 4 squares
        self.assertFalse(game.make_move('f4', 'b8'))

        # Wombat must move 1 square orthogonally
        self.assertTrue(game.make_move('b1', 'b2'))     # Exactly 1 orthogonal. Blocking not much to consider
        game.make_move('b7', 'b6')

        # Wombat cannot move 2 squares
        self.assertFalse(game.make_move('b2', 'b4'))

    def test_diagonal_pieces_direction(self):
        """Test that diagonal-moving pieces (kinkajou and cuttlefish) can move in their direction and also
        move 1 square orthogonally"""
        game = AnimalGame()

        # Kinkajou normal direction
        self.assertTrue(game.make_move('e1','b4'))
        game.make_move('e7', 'e6')
        # Kinkajou cannot move orthogonal more than 1 space
        self.assertFalse(game.make_move('b4','b7'))
        game.make_move('e6', 'e7')

        # Cuttlefish normal direction
        self.assertTrue(game.make_move('d1', 'd2'))
        game.make_move('e7', 'e6')
        # Cannot move orthogonal more than 1 space
        self.assertFalse(game.make_move('d2', 'b2'))
        game.make_move('e6', 'e7')

        # Kinkajou (normally diagonal) can move 1 square orthogonally
        self.assertTrue(game.make_move('c1', 'c2'))     # 1 orthogonal up
        game.make_move('c7', 'c6')
        self.assertTrue(game.make_move('c2', 'b2'))     # 1 orthogonal right
        game.make_move('c6', 'b6')  # 1 orthogonal left

        # Cuttlefish (normally diagonal) can move 1 square orthogonally
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('d1', 'd2'))    # 1 orthogonal up
        game2.make_move('d7', 'd6')
        self.assertTrue(game2.make_move('d2', 'c2'))    # 1 orthogonal left
        game2.make_move('d6', 'e6')                     # 1 orthogonal right

        #diagonal pieces cannot move 2 squares orthogonally
        self.assertFalse(game2.make_move('c2', 'c4'))

    def test_orthogonal_pieces_direction(self):
        """Test that orthogonal-moving pieces (okapi and wombat) can also move 1 square diagonally"""
        game = AnimalGame()

        # Okapi normal direction
        self.assertTrue(game.make_move('a1','a3'))
        game.make_move('c7', 'c6')
        self.assertFalse(game.make_move('a3', 'c5'))
        game.make_move('c6', 'c7')

        # Wombat normal direction
        self.assertTrue(game.make_move('b1', 'b2'))
        game.make_move('c7', 'c6')
        self.assertFalse(game.make_move('b2', 'd4'))
        game.make_move('c6', 'c7')

        game2 = AnimalGame()
        # Okapi (orthogonal) can move 1 square diagonally
        self.assertTrue(game2.make_move('a1', 'b2'))     # 1 diagonal
        game2.make_move('a7', 'b6')

        # Wombat (orthogonal) can move 1 square diagonally
        self.assertTrue(game2.make_move('b1', 'c2'))    # 1 diagonal
        game2.make_move('b7', 'c6')
        self.assertTrue(game2.make_move('c2', 'd3'))    # 1 diagonal
        game2.make_move('c6', 'd5')

        # orthogonal pieces cannot move 2 squares diagonally
        self.assertFalse(game2.make_move('d3', 'f5'))

    def test_sliding_pieces_blocked_by_intervening_pieces(self):
        """Test that sliding pieces (okapi and cuttlefish) are blocked by pieces and cannot move through or past them"""
        game = AnimalGame()

        # Okapi sliding blocked by friendly wombat in row 1
        self.assertFalse(game.make_move('a1', 'c1'))    # Wombat at b1 blocks
        self.assertFalse(game.make_move('a1', 'd1'))    # Still blocked

        # Move okapi up one so it can slide
        game.make_move('a1', 'a2')
        game.make_move('a7', 'a6')

        #okapi can slide horizontally
        self.assertTrue(game.make_move('a2', 'e2'))
        game.make_move('a6', 'a7')

        # Cuttlefish blocked by kinkajou on diagonal path
        game2 = AnimalGame()
        game2.make_move('c1', 'c2')  # Kinkajou blocks diagonal from d1 to b3
        game2.make_move('c7', 'c6')

        # Cuttlefish cannot slide past kinkajou at c2
        self.assertFalse(game2.make_move('d1', 'b3'))

        # Cuttlefish can move in unblocked direction
        self.assertTrue(game2.make_move('d1', 'e2'))

    def test_jumping_pieces_not_blocked(self):
        """Test that jumping pieces (kinkajou and wombat) can jump over other pieces and are not blocked"""
        game = AnimalGame()

        # Kinkajou jumps over any pieces in its path
        self.assertTrue(game.make_move('c1', 'f4'))
        game.make_move('e7', 'e6')

        # Move pieces to create more obstacles
        game.make_move('d1', 'd2')  # move cuttlefish up one
        game.make_move('e6', 'e7')  # filler
        game.make_move('a1', 'a3')  # okapi up one
        game.make_move('e7', 'e6')  # filler
        game.make_move('a3', 'e3')  #okapi horizontal 4 to the right
        game.make_move('e6', 'e7')  # filler
        # Kinkajou at f4 can still jump with cuttlefish and okapi pieces in the way
        self.assertTrue(game.make_move('f4', 'c1'))

        # Wombat jumping distance 1
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('b1', 'b2'))

    def test_cannot_capture_friendly_piece(self):
        """make_move will not work if attempting to capture friendly piece"""
        game = AnimalGame()
        self.assertFalse(game.make_move('a1','b1'))

    def test_can_capture_enemy_piece(self):
        """Test to see if capturing one piece works"""
        game = AnimalGame()
        game.make_move('c1','c2')
        game.make_move('c7', 'c6')
        game.make_move('c2', 'c3')
        game.make_move('c6', 'c5')
        game.make_move('c3', 'c4')

        self.assertTrue(game.make_move('c5','c4'))

    def test_tangerine_moves_first(self):
        """Game starts with tangerine turn first"""
        game = AnimalGame()
        # try making a move on tangerine's move
        result = game.make_move("b1","b2")
        self.assertTrue(result)

    def test_amethyst_cannot_move_first(self):
        """False will be returned if amethyst piece is tried to move first. Test also ensures player cannot move
        opponent's pieces"""
        game = AnimalGame()
        result = game.make_move("b7", "b6")
        self.assertFalse(result)

    def test_turn_order(self):
        """Ensure turns are respected. Players cannot move opponent pieces. If a move returns false, player still retains
        their turn."""
        game = AnimalGame()
        # Tangerine move first
        self.assertTrue(game.make_move('b1', 'b2'))

        # Player cannot move twice in a row or out of turn
        game.make_move('a7','a6')
        self.assertFalse(game.make_move('b7', 'b6'))

        # After failed move, it's still Amethyst's turn
        self.assertTrue(game.make_move('c1','c2'))
        self.assertFalse(game.make_move('a1', 'a2'))

        # Verify turns alternate
        game.make_move('a6', 'a5')  # Amethyst
        self.assertTrue(game.make_move('b2', 'b3'))  # Tangerine
        game.make_move('a5', 'a4')  # Amethyst

    def test_game_state(self):
        """Test that get_game_state() correctly reports UNFINISHED, TANGERINE_WON, and AMETHYST_WON based on the
         game status"""

        # Test game starts unfinished
        game = AnimalGame()
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

        # Test TANGERINE_WON when amethyst's cuttlefish is captured
        game2 = AnimalGame()
        game2.make_move('d1', 'd2')     # Tangerine
        game2.make_move('d7', 'd6')     # Amethyst
        game2.make_move('d2', 'd3')     # Tangerine
        game2.make_move('d6', 'd5')     # Amethyst
        game2.make_move('d3', 'd4')     # Tangerine
        game2.make_move('a7', 'a6')     # Amethyst
        game2.make_move('d4', 'd5')     # Capture amethyst's cuttlefish
        self.assertEqual(game2.get_game_state(), 'TANGERINE_WON')

        # Test AMETHYST_WON when tangerine's cuttlefish is captured
        game3 = AnimalGame()
        game3.make_move('d1', 'd2')     # Tangerine
        game3.make_move('d7', 'd6')     # Amethyst
        game3.make_move('d2', 'd3')     # Tangerine
        game3.make_move('d6', 'd5')     # Amethyst
        game3.make_move('d3', 'd4')     # Tangerine
        game3.make_move('d5', 'd4')     # Amethyst capture tangerine's cuttlefish

        self.assertEqual(game3.get_game_state(), 'AMETHYST_WON')

        # Test that game state doesn't change after win
        game3.make_move('a3', 'a4')
        self.assertEqual(game3.get_game_state(), 'AMETHYST_WON')

    if __name__ == '__main__':
        unittest.main()




