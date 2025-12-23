from heuristics.food_reward import food_reward
from heuristics.ghost_penalty import ghost_penalty




def evaluate_state(state):
    return (
        state.score
        + food_reward(state)
        - ghost_penalty(state)
    )