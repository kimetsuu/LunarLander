import os

class ArffLogger:
    def __init__(self, filename):
        # ARFF Output Filename
        self.filename = filename
        
        # Check if file exist and write headers if needed
        if not os.path.isfile(self.filename):
            self.write_arff_header()
    
    def write_arff_header(self):
        """Initialize the ARFF file with metadata"""
        with open(self.filename, "w") as file:
            file.write("@relation lunar_lander\n\n")
            file.write("@attribute x_pos numeric\n")
            file.write("@attribute y_pos numeric\n")
            file.write("@attribute x_vel numeric\n")
            file.write("@attribute y_vel numeric\n")
            file.write("@attribute angle numeric\n")
            file.write("@attribute ang_vel numeric\n")
            file.write("@attribute left_leg {0,1}\n")
            file.write("@attribute right_leg {0,1}\n")
            file.write("@attribute action {0,1,2,3}\n\n")
            file.write("@data\n")

    def get_line_data(self, game):
        """
        Return a string with the game state information to be saved to a file
        """
        left_leg = int(game.left_leg_contact)
        right_leg = int(game.right_leg_contact)

        line = f"{game.x_position},{game.y_position}," \
               f"{game.x_velocity},{game.y_velocity}," \
               f"{game.angle},{game.angular_velocity}," \
               f"{left_leg},{right_leg},{game.action}\n"
        return line

    def log(self, game):
        with open(self.filename, "a") as log_file:
            log_file.write(self.get_line_data(game))