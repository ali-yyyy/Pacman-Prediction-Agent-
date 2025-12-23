from utils.distance import manhattan




def ghost_penalty(state):
    penalty = 0
    for ghost in state.ghost_positions:
        dist = manhattan(state.pacman_pos, ghost)
        if dist == 0:
           penalty += 1000
        else:
           penalty += 5 / dist
    return penalty