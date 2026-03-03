import gymnasium as gym

# GRAVITY setting
# Moon gravity   -> -1.62
# Mars gravity   -> -3.72
# Earth gravity  -> -9.81 
GRAVITY = -1.62

# Environment configuration
ENV_NAME = "LunarLander-v3"

# GAME STATE CLASS
class GameState:
    def __init__(self, observation):
        """
        Initialize game state from Gymnasium observation
       
        The LunarLander-v3 observation space consists of 8 values:
        - obs[0]: x position (horizontal position of the lander)
        - obs[1]: y position (vertical position of the lander)
        - obs[2]: x velocity (horizontal velocity)
        - obs[3]: y velocity (vertical velocity)
        - obs[4]: angle (lander angle)
        - obs[5]: angular velocity (rotation speed)
        - obs[6]: left leg contact (1.0 if touching ground, 0.0 otherwise)
        - obs[7]: right leg contact (1.0 if touching ground, 0.0 otherwise)
        """
        self.x_position = observation[0]
        self.y_position = observation[1]
        self.x_velocity = observation[2]
        self.y_velocity = observation[3]
        self.angle = observation[4]
        self.angular_velocity = observation[5]
        self.left_leg_contact = observation[6]
        self.right_leg_contact = observation[7]
       
        # Store raw observation for convenience
        self.observation = observation
       
        # Score tracking
        self.score = 0.0
        self.episode_reward = 0.0
       
        # Current action
        self.action = 0 # Default to ACTION_NOTHING

    def update(self, observation, reward):
        """Update state with new observation and reward"""
        self.x_position = observation[0]
        self.y_position = observation[1]
        self.x_velocity = observation[2]
        self.y_velocity = observation[3]
        self.angle = observation[4]
        self.angular_velocity = observation[5]
        self.left_leg_contact = observation[6]
        self.right_leg_contact = observation[7]
        self.observation = observation
        self.episode_reward += reward
        self.score = self.episode_reward

    def reset(self, observation):
        """Reset state for a new episode"""
        self.__init__(observation)

def print_state(game):
    """
    Print the current game state to the terminal
    This function shows all available information about the lander
    """
    print("--------GAME STATE--------")
    print(f"Position: X = {game.x_position:.3f}, Y = {game.y_position:.3f}")
    print(f"Velocity: X = {game.x_velocity:.3f}, Y = {game.y_velocity:.3f}")
    print(f"Angle: {game.angle:.3f} rad ({game.angle * 180 / 3.14159:.1f} deg)")
    print(f"Angular Velocity: {game.angular_velocity:.3f}")
    print(f"Left Leg Contact: {game.left_leg_contact:.1f}")
    print(f"Right Leg Contact: {game.right_leg_contact:.1f}")
    print(f"Score: {game.score:.2f}")
    print(f"Last Action: {game.action}")
    print("--------------------------")