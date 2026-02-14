import random

RT = list(range(1, 91))
called_numbers = []

num_players = int(input("Enter number of players: "))
players = {}

for i in range(1, num_players + 1):
    name = input(f"Enter name of Player {i}: ")
    players[name] = random.sample(RT, 15)

def show_ticket(ticket):
    for i in range(0, 15, 5):
        print(*ticket[i:i+5])
    print()

def show_winner():
    print("\nFinal Results:\n")

    for name in players:
        print(f"{name} - Remaining numbers: {len(players[name])}")

    min_remaining = min(len(ticket) for ticket in players.values())
    winners = [name for name in players if len(players[name]) == min_remaining]

    if len(winners) == 1:
        print(f"\nWinner is {winners[0]} (Least remaining numbers)")
    else:
        print("\nGame is a tie between:", ", ".join(winners))

print("\nTambola Game Started")

for name, ticket in players.items():
    print(f"\nTicket for {name}:")
    show_ticket(ticket)

game_over = False

while not game_over:
    user_input = input("\nEnter number to call (or type exit): ")

    if user_input.lower() == "exit":
        show_winner()
        break

    if not user_input.isdigit():
        print("Invalid input.")
        continue

    number = int(user_input)

    if number not in RT:
        print("Number must be between 1 and 90.")
        continue

    if number in called_numbers:
        print("Number already called.")
        continue

    called_numbers.append(number)

    print("Called number:", number)

    for name in players:
        if number in players[name]:
            print(f"{name} has the number. Crossing it.")
            players[name].remove(number)

            if len(players[name]) == 0:
                print(f"\n{name} completed the ticket and wins the game.")
                game_over = True
                break

    print("\nUpdated Tickets:")
    for name, ticket in players.items():
        print(f"\n{name}:")
        show_ticket(ticket)
