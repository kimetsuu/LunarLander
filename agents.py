import pygame

# Action definitions
ACTION_NOTHING = 0      # Do nothing
ACTION_LEFT_ENGINE = 1  # Fire left orientation engine (Rotates Clockwise)
ACTION_MAIN_ENGINE = 2  # Fire main engine (downward thrust)
ACTION_RIGHT_ENGINE = 3 # Fire right orientation engine (Rotates Counter-Clockwise)

class RuleBasedAgent:
    def move_tutorial_1(self, game):
        """
        Implement rule-based agent to land the spacecraft
        """
        # Control descent: if high, allow to fall faster, if close to ground - slow down
        if game.y_position < 0.5:
            target_y_vel = -0.15
        else:
            target_y_vel = -0.35

        # If falling faster than target - fire main engine to slow down
        if game.y_velocity < target_y_vel:
            return ACTION_MAIN_ENGINE

        # Control centering: to move left - tilt to the right; to move right - tilt to the left
        target_angle = (game.x_position * 0.5) + (game.x_velocity * 1.0)
       
        # Clamp target angle so we don't flip over (e.g., max 0.4 radians)
        target_angle = max(-0.4, min(0.4, target_angle))

        # Control stabilization
        angle_error = target_angle - game.angle
       
        # Threshold to prevent jittering (hysteresis)
        threshold = 0.05

        if angle_error > threshold: # to increase angle - fire left engine
            return ACTION_LEFT_ENGINE
        elif angle_error < -threshold: # to decrease angle - fire right engine
            return ACTION_RIGHT_ENGINE

        # Do nothing if stable
        return ACTION_NOTHING

def move_keyboard(keys_pressed):
    """
    Convert keyboard input to action
    """
    if keys_pressed[pygame.K_UP] or keys_pressed[pygame.K_w]:
        return ACTION_MAIN_ENGINE
    elif keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_a]:
        return ACTION_LEFT_ENGINE
    elif keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_d]:
        return ACTION_RIGHT_ENGINE
    else:
        return ACTION_NOTHING