class Card:
    """ Гральна карта. """

    RANKS = ["Т", "2", "3", "4", "5", "6", "7",
              "8", "9", "10", "В", "Д", "К",]

    # ♠, ♥, ♦, ♣
    SUITS = [u"\u2660", u"\u2665", u"\u2666", u"\u2663"]

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        rep = self.rank + self.suit
        return rep

class Unprintable_Card(Card):
    """ Карта, номінал та маст якої 
    не можуть бути виведені на екран. """

class Positionable_Card(Card):
    """ Карта, яку можна покласти
     обличчям або сорочкою вгору. """

    def __init__(self, rank, suit, face_up=True):
        super().__init__(rank, suit)
        self.is_face_up = face_up
    def __str__(self):
        if self.is_face_up:
            rep = super().__str__()
        else:
            rep = "XX"
        return rep
    def flip(self):
        self.is_face_up = not self.is_face_up

card1 = Card("Т", Card.SUITS[0])
card2 = Unprintable_Card("Т", Card.SUITS[0])
card3 = Positionable_Card("Т", Card.SUITS[0])
print("Друкую об'єкт Card:")
print(card1)
print("\nДрукую об'єкт Unprintable_Card:")
print(card2)
print("\nДрукую об'єкт Positionable_Card:")
print(card3)
print("\nПеревертаю об'єкт Positionable_Card:")
card3.flip()
print("Друкую об'єкт Positionable_Card:")
print(card3)


class Hand:
    """ Рука: набір карт на руках одного гравця. """

    def __init__(self):
        self.cards = []

    def __str__(self):
        if self.cards:
            rep = ""
            for card in self.cards:
                rep += str(card) + "\t"
        else:
            rep = "<пусто>"
        return rep

    def clear (self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def give(self, card, other_hand):
        self.cards.remove(card)
        other_hand.add(card)

class Deck(Hand):
    """ Колода гральних карт. """

    def populate(self):
        for suit in Card.SUITS:
            for rank in Card.RANKS:
                self.add(Card(rank, suit))

    def shuffle(self):
        import random
        random.shuffle(self.cards)

    def deal(self, hands, per_hand=1):
        for rounds in range(per_hand):
            for hand in hands:
                if self.cards:
                    top_card = self.cards[0]
                    self.give(top_card, hand)
                else:
                    print("Не можу більше здавати:"
                          "карти закінчилися!")

# main
deck1 = Deck()
print("Створено нову колоду.")
print("Ось ця колода:")
print(deck1)

deck1.populate()
print("\nУ колоді з'явилися карти:")
print("Ось як вона виглядає тепер:")
print(deck1)

deck1.shuffle()
print("\nКолода перемішана:")
print("Ось як вона виглядає тепер:")
print(deck1)

my_hand = Hand()
your_hand = Hand()
hands = [my_hand, your_hand]
deck1.deal(hands, per_hand=5)
print("\nМені та вам на руки роздано по 5 карт.")
print("У мене на руках:")
print(my_hand)
print("У вас на руках:")
print(your_hand)
print("\nЗалишилось у колоді:")
print(deck1)

deck1.clear()
print("\nКолода пуста.")
print("Ось як вона виглядає тепер:", deck1)


card1 = Card(rank="Т", suit=Card.SUITS[0])
print("Виводжу на екран об'єкт-карту:")
print(card1)

card2 = Card(rank="2", suit=Card.SUITS[0])
card3 = Card(rank="3", suit=Card.SUITS[0])
card4 = Card(rank="4", suit=Card.SUITS[0])
card5 = Card(rank="5", suit=Card.SUITS[0])

print("\nВиводжу ще чотири карти:")
print(card2)
print(card3)
print(card4)
print(card5)

my_hand = Hand()
print("\nДрукую карти, які у мене на руках до роздачі:")
print(my_hand)

my_hand.add(card1)
my_hand.add(card2)
my_hand.add(card3)
my_hand.add(card4)
my_hand.add(card5)
print("\nДрукую п'ять карт, які зявилися у мене на руках:")
print(my_hand)

your_hand = Hand()
my_hand.give(card1, your_hand)
my_hand.give(card2, your_hand)
print("\nПерші дві з моїх карт я передав вам.")
print("Тепер у вас на руках:")
print(your_hand)
print("А у мене на руках:")
print(my_hand)

my_hand.clear()
print("\nА у мене на руках після того, як я скинув усі карти:")
print(my_hand)