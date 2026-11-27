




seed = 5
def irand():
  global seed
  seed ^= (seed<<13)&0xffffff
  seed ^= (seed>>17)
  seed ^= (seed<<5)&0xffffff
  return float(seed)/((0xffffff))


#Write a fn to shuffle a list of items


items = [((n%7)+1, ['B', 'O', '+', '*','T'][n%5]) for n in range(20)]




#creates a list

def shuffle(items):
   # s = len(items)
    for n in range(len(items)):
    #for n in range s:
       index_1 = int(irand() * len(items))
      # int(index_1)
       index_2 = int(irand() * len(items))
       items[index_1], items[index_2] = items[index_2], items[index_1]
    return(items)
#print(irand())
#print(irand())
#print(irand())
#print((shuffle(items)))


player_1 = []
player_2 = []
market = []
#print(items)
#[start:end]
player_1 = items[:5]
player_2 = items[5:10]
market = items[10:]

items = items[10:]

playing_card = market[0]
market.pop(0)

print(f"player1:{player_1}")
print(f"Player2:{player_2}")
print(f"Starting card:{playing_card}")
print(f"Cards remaining in market: {len(market)}")

current_player = int(input("Enter current player: " ))


current_hand = []
if current_player == 1:
   current_hand = player_1
   print(f"Your cards: {current_hand}")
elif current_player == 2:
   current_hand = player_2
   print(f"Your cards: {current_hand}")
else:
   print("Invalid number, choose btw 1 and 2")

top_number = []
top_symbol = []

















    
       
  
