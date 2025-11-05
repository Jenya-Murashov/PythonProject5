import random


def roll():
    return random.randint(2, 12)


def play_round(player, computer, bet):
    if player > computer:
        return bet, bet
    elif player < computer:
        return -bet, -bet
    else:
        return 0, 0


# Основная игра
def run_game(start_balance, rounds, bet_strategy):
    balance = start_balance
    log = []

    for round_idx in range(rounds):
        bet = bet_strategy(balance, round_idx)

        if not isinstance(bet, int) or bet <= 0 or bet > balance:
            raise ValueError("Неверная ставка")

        player_roll = roll()
        computer_roll = roll()

        profit, change = play_round(player_roll, computer_roll, bet)

        balance += change

        result_message = f"R{round_idx + 1}: you={player_roll}, cpu={computer_roll}"
        if profit > 0:
            result_message += f" → +{profit}, balance={balance}"
        elif profit < 0:
            result_message += f" → {profit}, balance={balance}"
        else:
            result_message += ", ничья"
        log.append(result_message)

    return balance, log


def fixed_bet_strategy(balance, _):
    return max(int(balance * 0.01), 1)


START_BALANCE = 1000
ROUNDS = 5

final_balance, game_log = run_game(START_BALANCE, ROUNDS, fixed_bet_strategy)

print("\n".join(game_log))
print(f"\nFinal balance: {final_balance}")
