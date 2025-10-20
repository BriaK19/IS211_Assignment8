"""
IS211_Assignment8 - Pig Game using Factory and Proxy Design Patterns
"""

import random
import argparse
import time


# ------------------------------
# PLAYER CLASSES
# ------------------------------

class Player:
    """Base Player class for both human and computer players."""
    def __init__(self, name):
        self.name = name
        self.score = 0

    def roll(self):
        """Simulates rolling a six-sided die."""
        return random.randint(1, 6)

    def take_turn(self):
        """Human player's turn — manual input for decision."""
        turn_total = 0
        while True:
            roll = self.roll()
            print(f"{self.name} rolled a {roll}.")
            if roll == 1:
                print("Rolled a 1! Turn over, no points added.")
                return 0
            else:
                turn_total += roll
                print(f"Current turn total: {turn_total}, Total score: {self.score}")
                choice = input("Roll again? (y/n): ").lower()
                if choice != 'y':
                    break
        return turn_total


class ComputerPlayer(Player):
    """Computer player that follows a basic strategy."""
    def take_turn(self):
        turn_total = 0
        while True:
            roll = self.roll()
            print(f"{self.name} rolled a {roll}.")
            if roll == 1:
                print(f"{self.name} rolled a 1! Turn over, no points added.")
                return 0
            else:
                turn_total += roll
                if turn_total >= min(25, 100 - self.score):
                    print(f"{self.name} decides to hold with {turn_total} points this turn.")
                    break
        return turn_total


# ------------------------------
# FACTORY CLASS
# ------------------------------

class PlayerFactory:
    """Factory pattern for creating Player or ComputerPlayer instances."""
    @staticmethod
    def create_player(player_type, name):
        if player_type.lower() == "human":
            return Player(name)
        elif player_type.lower() == "computer":
            return ComputerPlayer(name)
        else:
            raise ValueError("Invalid player type. Must be 'human' or 'computer'.")


# ------------------------------
# GAME CLASS
# ------------------------------

class Game:
    """Main Pig game logic."""
    def __init__(self, player1, player2):
        self.players = [player1, player2]
        self.current_player_index = 0
        self.winner = None

    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index

    def play(self):
        print("\nStarting Pig Game!\n")
        while not self.is_over():
            player = self.players[self.current_player_index]
            print(f"\n{player.name}'s turn (Score: {player.score})")
            turn_points = player.take_turn()
            player.score += turn_points
            print(f"{player.name}'s total score: {player.score}")

            if player.score >= 100:
                self.winner = player
                break
            self.switch_player()
        self.declare_winner()

    def is_over(self):
        return any(p.score >= 100 for p in self.players)

    def declare_winner(self):
        if self.winner:
            print(f"\n🎉 {self.winner.name} wins with {self.winner.score} points! 🎉")
        else:
            print("Game ended with no winner.")


# ------------------------------
# PROXY CLASS (TIMED GAME)
# ------------------------------

class TimedGameProxy:
    """Proxy for adding a 1-minute timer to the Pig game."""
    def __init__(self, game):
        self.game = game
        self.start_time = time.time()

    def play(self):
        print("\nStarting Timed Pig Game (1-minute limit)!\n")
        while not self.game.is_over():
            elapsed = time.time() - self.start_time
            if elapsed >= 60:
                print("\n⏰ Time's up! Determining winner by score...")
                self.declare_winner_by_score()
                return

            player = self.game.players[self.game.current_player_index]
            print(f"\n{player.name}'s turn (Score: {player.score})")
            turn_points = player.take_turn()
            player.score += turn_points
            print(f"{player.name}'s total score: {player.score}")

            if player.score >= 100:
                self.game.winner = player
                break
            self.game.switch_player()
        self.game.declare_winner()

    def declare_winner_by_score(self):
        """If time expires, declare winner based on current score."""
        scores = [(p.name, p.score) for p in self.game.players]
        scores.sort(key=lambda x: x[1], reverse=True)
        winner = scores[0]
        print(f"Winner by score is {winner[0]} with {winner[1]} points!")


# ------------------------------
# MAIN FUNCTION
# ------------------------------

def main():
    parser = argparse.ArgumentParser(description="Play the Pig Game with optional timed mode.")
    parser.add_argument("--player1", required=True, choices=["human", "computer"], help="Type of Player 1.")
    parser.add_argument("--player2", required=True, choices=["human", "computer"], help="Type of Player 2.")
    parser.add_argument("--timed", action="store_true", help="Play a timed version (1-minute limit).")
    args = parser.parse_args()

    player1 = PlayerFactory.create_player(args.player1, "Player 1")
    player2 = PlayerFactory.create_player(args.player2, "Player 2")

    game = Game(player1, player2)
    if args.timed:
        game = TimedGameProxy(game)

    game.play()


if __name__ == "__main__":
    main()

