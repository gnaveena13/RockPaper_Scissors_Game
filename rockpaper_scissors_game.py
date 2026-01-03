#Rock Paper Scissors Game

import random 

VALID_CHOICES = ("rock", "paper", " scissors")

def get_player_choice():
    while True:
        choice = input("Enter your choice (rock/paper/scissors): ").strip().lower()
        if choice in VALID_CHOICES:
            return choice
        print("Invalid choice. Please try again.\n")
        

def get_computer_choice():
    return random.choice(VALID_CHOICES)


def determine_winner(player, computer):
     if player == computer:
         return "tie"
     
     rules = {
         "rock": "scissors",
         "paper":"rock",
         "scissors": "paper",
     }
     
     return "player" if rules[player] == computer else "computer"

def main():
    player_score = 0 
    computer_score = 0 
    
    print("\nWelcome to Rock-Paper-Scissors")
    print("-----------------------------")
    
    while True:
        player_choice = get_player_choice()
        computer_choice = get_computer_choice()
        
        winner = determine_winner(player_choice, computer_choice)
        
        if winner == "player":
            player_score += 1 
        elif winner == "computer":
            computer_score += 1 
            
        print(f"\n--- Round Result ---")
        print(f"Player  : {player_choice}")
        print(f"Computer : {computer_choice}")
        print("Result :", "It's a tie!" if winner == "tie"
              else "You win!" if winner == "player"
              else "Computer wins!")
        print(f"\nScore -> Player: {player_score}| Computer: {computer_score}")
        
        while True:   
           play_again = input("\nPlay another round? (yes/no): ").strip().lower()
           if play_again in ("yes", "no"):
               break 
           print("Please type only 'yes' or 'no'.")
        
        if play_again == "No":
            print("\nThank you for playing. Goodbye!")
            break 
        
if __name__ == "__main__":
    main()