from card import Card
from unprintable_card import Unprintable_Card
from positionable_card import Positionable_Card
from hand import Hand
from deck import Deck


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


deck1 = Deck()

print("\nСтворено нову колоду.")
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

print("\nВиводжу на екран об'єкт-карту:")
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

print("\nДрукую п'ять карт, які з'явилися у мене на руках:")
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
