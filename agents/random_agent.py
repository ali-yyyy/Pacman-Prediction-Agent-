import random
from game.rules import get_legal_actions


class RandomAgent:
    def get_action(self, game_state):
      actions = get_legal_actions(game_state.pacman_pos, game_state.walls)
      return random.choice(actions)