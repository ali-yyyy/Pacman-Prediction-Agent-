from utils.distance import manhattan




def food_reward(state):
    if not state.food:
       return 0


    distances = [manhattan(state.pacman_pos, food) for food in state.food]
    return 10 / min(distances)