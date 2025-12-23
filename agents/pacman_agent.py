from game.rules import get_legal_actions
from heuristics.evaluation import evaluate_state


class PacmanAgent:
    def get_action(self, game_state):
        best_score = float('-inf')
        best_action = None


        for action in get_legal_actions(game_state.pacman_pos, game_state.walls):
            next_state = simulate(game_state, action)
            score = evaluate_state(next_state)
            if score > best_score:
               best_score = score
               best_action = action


            return best_action




def simulate(state, action):
    new_state = state.copy()
    dx, dy = action
    new_pos = (state.pacman_pos[0] + dx, state.pacman_pos[1] + dy)
    new_state.pacman_pos = new_pos


    if new_pos in new_state.food:
        new_state.food.remove(new_pos)
        new_state.score += 10


    return new_state