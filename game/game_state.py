class GameState:
   def __init__(self, pacman_pos, ghost_positions, food, walls, score=0):
       self.pacman_pos = pacman_pos
       self.ghost_positions = ghost_positions
       self.food = food
       self.walls = walls
       self.score = score


   def copy(self):
       return GameState(
       self.pacman_pos,
       list(self.ghost_positions),
       set(self.food),
       set(self.walls),
       self.score
       )