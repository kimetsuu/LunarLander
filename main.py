import gymnasium as gym
import pygame
import time
from environment import GameState, GRAVITY, ENV_NAME, print_state
from agents import RuleBasedAgent, move_keyboard
from logger import ArffLogger

# Agent mode: Set to True to use the agent, False for keyboard control
USE_AGENT = True

def main():
    """Main game loop"""
    print("=" * 50)
    print("LUNAR LANDER")
    print("=" * 50)
    print("\nInitializing environment...")
   
    # Initialize pygame for keyboard input
    pygame.init()
   
    # Create the environment with human rendering and configured gravity
    env = gym.make(ENV_NAME, gravity=GRAVITY, render_mode="human")
   
    print(f"Environment: {ENV_NAME}")
    print(f"Gravity: {GRAVITY}")
   
    if USE_AGENT:
        print("\nRunning in AGENT mode")
    else:
        print("\nRunning in KEYBOARD mode")
        print("Controls (focus on the game window!):")
        print("  W or UP arrow    -> Fire main engine (slow descent)")
        print("  A or LEFT arrow  -> Fire left engine (rotate clockwise)")
        print("  D or RIGHT arrow -> Fire right engine (rotate counter-clockwise)")
        print("  Q or ESC         -> Quit game")
   
    print("\nGoal: Land safely on the pad between the two flags!")
    print("-" * 50)
   
    # Initialize the environment
    observation, info = env.reset()
    game = GameState(observation)
    agent = RuleBasedAgent()
    logger = ArffLogger("all data lunarlander.arff")
   
    # FPS controller
    clock = pygame.time.Clock()
    episode_count = 0
    running = True

    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                        running = False
           
            if not running:
                break
           
            # Determine action based on USE_AGENT variable
            if USE_AGENT:
                action = agent.move_tutorial_1(game)
            else:
                keys_pressed = pygame.key.get_pressed()
                action = move_keyboard(keys_pressed)
           
            # Store action in game state
            game.action = action
            logger.log(game)
           
            # Execute action
            observation, reward, terminated, truncated, info = env.step(action)
           
            # Update game state
            game.update(observation, reward)
            print_state(game)
           
            # Check if episode ended
            if terminated or truncated:
                episode_count += 1
                if terminated:
                    if game.score > 0:
                        print(f"\n*** EPISODE {episode_count} COMPLETE! Final Score: {game.score:.2f} ***")
                        if game.left_leg_contact and game.right_leg_contact:
                            print("*** SUCCESSFUL LANDING! ***\n")
                        else:
                            print("*** Landed but not on both legs ***\n")
                    else:
                        print(f"\n*** CRASH! Episode {episode_count} Final Score: {game.score:.2f} ***\n")
                else:
                    print(f"\n*** Episode {episode_count} truncated. Final Score: {game.score:.2f} ***\n")
               
                # Reset environment
                time.sleep(1)
                observation, info = env.reset()
                game.reset(observation)
                print("New episode started!\n")
           
            # Control frame rate
            clock.tick(30)
           
    except KeyboardInterrupt:
        print("\n\nGame interrupted by user.")
    finally:
        env.close()
        pygame.quit()
        print(f"\nGame ended. Total episodes: {episode_count}")
        print("Thank you for playing!")

if __name__ == "__main__":
    main()