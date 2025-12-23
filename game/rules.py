from game.directions import ALL_DIRECTIONS


def is_wall(pos, walls):
    return pos in walls




def get_legal_actions(pos, walls):
    actions = []
    for dx, dy in ALL_DIRECTIONS:
        new_pos = (pos[0] + dx, pos[1] + dy)
        if not is_wall(new_pos, walls):
           actions.append((dx, dy))
    return actions