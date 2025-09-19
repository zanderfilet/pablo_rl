# Game engine for Pablo
import random
random.seed(42)
# Variables:
#   Current_player (0 - 3)
#   Turn (0+)

class Deck: 
    def __init__(self):
        self.index_location = {i: 5 for i in range(52)} #0-p0, 1-p1, ..., 4-discarded, 5-in_deck
        self.known_cards = [set(), set(), set(),set()]
        self.player_card_count = [4,4,4,4]

        self.deck = [i for i in range(52)]  #contains indexes of unshuffled cards in order (pop to get next card in deck)
        random.shuffle(self.deck)

        for player in range(4):
            player_cards = []
            for _ in range(4):
                card_index = self.deck.pop()
                player_cards.append(card_index)
                self.index_location[card_index] = player # deal cards to players
            
            self.known_cards[player].update(player_cards[:2]) # player knows first two cards in hand

    # Information functions
    def card_value(self, index):
        #returns the value of an index
        if index < 51:
            return index//4 + 1
        else:
            return -1

    def card_location(self, index):
        #returns the location in the deck of the card
        return self.index_location[index]
    
    def number_known_cards(self, player):
        #returns the number of cards known by a player
        return len(self.known_cards[player])
    
    def player_index(self, player):
        #returns the indexes of cards known by player
        return self.known_cards[player]
    
    def player_values(self, player):
        #returns the values of the cards known by player
        return [self.card_value(card_index) for card_index in self.known_cards_index(player)]
        
    def known_card_locations(self, player):
        #returns the locations of the cards known by player
        return [self.card_location(card_index) for card_index in self.known_cards_index(player)]
    
    def player_card_count(self, player):
        #returns the number of cards in a players hand
        return self.player_card_count[player]
    
    # Action functions
    def sample_card(self, player):
        # sample the next card in the deck, add info to current player
        card_index = self.deck.pop()
        self.known_cards[player].add(card_index)
        return card_index
    
    def discard_card(self, card_index):
        # discards a card from a players hand, add info to all players
        for player_i in range(4): self.known_cards[player_i].add(card_index)
        self.index_location[card_index] = 4 # discarded
        return True

    def swap_cards(self, source_index, target_index):
        # swaps the cards at source_index and target_index between players
        source_location = self.index_location[source_index]
        target_location = self.index_location[target_index]
        self.index_location[source_index] = target_location
        self.index_location[target_index] = source_location
        return True

    def snap_cards(self, player, card_index): # revise later to allow snapping opponent cards
        # discard card_index, decrease player card count
        self.player_card_count[player] -= 1
        self.index_location[card_index] = 4 # discarded
        return True 

    def pretty_print_deck(self):
        # takes all player's cards, known cards and unknown cards and prints their associated card values
        print("****")

        for player in range(4):
            player_assigned_cards = [index for index, location in self.index_location.items() if location == player]            
            assigned_cards_str = ", ".join([f"{index} ({self.card_value(index)})" for index in player_assigned_cards])
            
            known_cards_list = list(self.known_cards[player])            
            known_cards_str = ", ".join([f"{index} ({self.card_location(index)})" for index in known_cards_list])
            
            own_cards = set(player_assigned_cards) & self.known_cards[player]
            own_cards_str = ", ".join([f"{index}" for index in sorted(own_cards)])
            
            opponent_cards = [index for index in self.known_cards[player] if self.card_location(index) in [0,1,2,3] and self.card_location(index) != player]
            opponent_cards_str = ", ".join([f"{index}" for index in opponent_cards])
            
            print(f" p{player}'s ({self.player_card_count[player]}) cards: {assigned_cards_str}")
            print(f"  p{player} knows: {known_cards_str}")
            print(f"  p{player} hand: {own_cards_str}")
            print(f"  p{player} knows opp: {opponent_cards_str}")
            print("---")

class GameState:
    def __init__(self, state_variables):
        self.current_player = 0
        self.turn = 0
        self.deck = Deck()


    def pickup_card_deck(self, player, index):
        #pick up random card from deck
        return True
    
    def switch_card(self, source, target):
        #
        return True
    

    def discard_card():
        #adds the card to the discard pule. Card info added to all players info
        pass

    def snap_card():
        #discards the card and changes the number of cards in a players hand
        pass

    def reveal_info(self, player, location):
        #shows card to player, adding seen card to players info
        pass


deck_instance = Deck()
#deck_instance.pretty_print_deck()
#card = deck_instance.sample_card(0)
#deck_instance.pretty_print_deck()
#deck_instance.discard_card(card)
#deck_instance.pretty_print_deck()
deck_instance.pretty_print_deck()
deck_instance.swap_cards(2, 5)
deck_instance.pretty_print_deck()