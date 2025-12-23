from game.game_state import GameState
from agents.pacman_agent import PacmanAgent


# Simple hardcoded maze
walls = {(0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),
        (3,0),(3,1),(3,2),(3,3),(3,4),(3,5),(3,6)}


food = {(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(2,4),(2,5)}


game_state = GameState(
    pacman_pos=(1,1),
    ghost_positions=[(1,5)],
    food=food,
    walls=walls
)


agent = PacmanAgent()


for step in range(20):
    action = agent.get_action(game_state)
    dx, dy = action
    game_state.pacman_pos = (
        game_state.pacman_pos[0] + dx,
        game_state.pacman_pos[1] + dy
    )
    print(f"Step {step}: Pac-Man at {game_state.pacman_pos}")