import random

SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']


def card_value(rank):
    if rank in ['J', 'Q', 'K']:
        return 10
    elif rank == 'A':
        return 11
    return int(rank)


def hand_total(hand):
    total = sum(card_value(r) for r in hand)
    aces = hand.count('A')
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total


def build_deck():
    return [rank for rank in RANKS for _ in SUITS]


def ai_should_hit(hand, dealer_upcard):
    total = hand_total(hand)
    has_ace = 'A' in hand and hand_total(hand) != sum(
        card_value(r) for r in hand if r != 'A') + 1

    # Soft hand logic
    if has_ace and total <= 17:
        return True

    # Hard hand logic with dealer upcard awareness
    dealer_val = card_value(dealer_upcard)
    if total <= 11:
        return True
    if total == 12:
        return dealer_val not in [4, 5, 6]
    if 13 <= total <= 16:
        return dealer_val >= 7
    return False  # Stand on 17+


def play_round(deck):
    random.shuffle(deck)
    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]

    # AI plays
    while ai_should_hit(player, dealer[0]):
        player.append(deck.pop())
        if hand_total(player) > 21:
            return 'dealer'

    # Dealer plays (hits on soft 17)
    while hand_total(dealer) < 17:
        dealer.append(deck.pop())
        if hand_total(dealer) > 21:
            return 'player'

    p, d = hand_total(player), hand_total(dealer)
    if p > d:
        return 'player'
    elif d > p:
        return 'dealer'
    return 'draw'


def simulate(rounds=500):
    results = {'player': 0, 'dealer': 0, 'draw': 0}
    for _ in range(rounds):
        deck = build_deck() * 6  # 6-deck shoe
        results[play_round(deck)] += 1

    print(f"\n--- Simulation Results ({rounds} rounds) ---")
    print(f"AI Wins    : {results['player']}  ({results['player']/rounds*100:.1f}%)")
    print(f"Dealer Wins: {results['dealer']}  ({results['dealer']/rounds*100:.1f}%)")
    print(f"Draws      : {results['draw']}   ({results['draw']/rounds*100:.1f}%)")


if __name__ == '__main__':
    simulate(500)
