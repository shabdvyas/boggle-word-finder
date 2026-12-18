"""Boggle: find all dictionary words traceable on the board."""
import random

WORDS = """cat dog bird fish tree leaf star moon sun sky rain snow wind fire
earth water stone river lake ocean mountain valley forest garden flower
apple banana mango grape lemon peach pear plum kiwi melon berry cherry
house school book pen pencil paper desk chair table door window room
king queen prince castle dragon knight sword shield crown treasure gold
music song dance guitar piano drum violin trumpet flute rhythm melody
happy smile laugh dream hope love peace joy brave kind gentle bright
run jump swim climb fly sing read write draw paint build play learn
red blue green yellow orange purple pink brown black white silver
train plane boat ship car bus cycle road bridge city village farm
bread milk cheese rice cake honey sugar salt pepper tea coffee
lion tiger elephant monkey zebra giraffe panda koala penguin owl fox
winter summer spring autumn morning evening night today tomorrow
stone bone cone tone lone zone home dome foam roam goal coal seal
team steam dream cream stream gleam beam seam lean mean bean dean
rate late gate date fate mate plate slate crate state taste waste
care dare fare hare mare pare rare share stare glare flare scare
line mine pine vine wine shine spine twine dine fine nine sign
song long strong wrong along belong among throng gong dong pong
art part cart dart mart start smart chart heart earth hearth
eat seat beat heat meat neat peat treat wheat cheat pleat
age cage page rage sage stage wage engage image manage village
ice dice mice nice rice slice spice twice price device advice
one bone cone done gone lone none tone zone alone stone phone
top hop mop pop cop drop shop stop crop prop chop flop slop
pet net wet get let set bet met yet jet vet debt fret threat
big dig fig gig jig pig rig wig twig sprig brig
sun run fun gun bun nun pun stun spun shun
day bay hay jay lay may pay ray say way play clay tray stay
see bee fee lee pee tee tree free flee glee knee three
go no so do to or an in on at by my we me he be
cat bat fat hat mat pat rat sat vat chat flat that brat
dog fog hog jog log bog cog frog clog blog smog
bed fed led red wed shed sled bled fled sped
cup pup sup dup gup
map cap gap lap nap rap sap tap wrap clap flap snap trap
bus gus mus pus thus plus fuss muss
egg leg peg beg keg meg
arm farm harm charm alarm
ear fear hear near tear wear year clear dear gear rear sear
air fair hair lair pair stair chair flair
oil boil coil foil soil toil spoil broil
out bout gout lout pout rout shout spout trout clout flout
old bold cold fold gold hold mold sold told scold
end bend fend lend mend rend send tend wend blend spend trend
and band hand land sand wand bland brand grand stand strand
ink blink drink link pink rink sink think wink shrink stink
unk bunk dunk funk gunk hunk junk lunk punk sunk trunk chunk
ast bast cast fast gast hast last mast past vast blast
est best cest fest gest jest lest nest pest rest test vest west zest chest crest quest
ist fist gist hist jist kist list mist pist rist sist tist vist wist xist
ost bost cost dost fost gost host jost kost lost most nost post rost sost tost vost wost
ust bust cust dust fust gust hust just kust lust must nust pust rust sust tust vust wust
""".split()
WORD_SET = set(WORDS)
PREFIXES = {w[:i] for w in WORD_SET for i in range(1, len(w))}

def make_board(seed=42):
    rng = random.Random(seed)
    letters = "etaoinshrdlcumwfgypbvkjxqz"
    weights = [12, 9, 8, 7, 7, 7, 6, 6, 6, 4, 4, 3, 3, 3, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]
    return [[rng.choices(letters, weights)[0] for _ in range(4)] for _ in range(4)]

def neighbours(r, c, size=4):
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            nr, nc = r + dr, c + dc
            if (dr or dc) and 0 <= nr < size and 0 <= nc < size:
                yield nr, nc

def find_words(board, min_len=3):
    found = {}
    def dfs(r, c, word, path):
        word += board[r][c]
        if word not in PREFIXES and word not in WORD_SET:
            return
        if len(word) >= min_len and word in WORD_SET:
            found.setdefault(word, list(path))
        for nr, nc in neighbours(r, c, len(board)):
            if (nr, nc) not in path:
                dfs(nr, nc, word, path + [(nr, nc)])
    for r in range(len(board)):
        for c in range(len(board)):
            dfs(r, c, "", [(r, c)])
    return found

def score(word):
    return {3: 1, 4: 1, 5: 2, 6: 3, 7: 5}.get(len(word), 11 if len(word) >= 8 else 0)

if __name__ == "__main__":
    board = make_board()
    for row in board:
        print(" ".join(ch.upper() for ch in row))
    found = find_words(board)
    ranked = sorted(found, key=lambda w: (-score(w), -len(w), w))
    print(f"\nFound {len(found)} words, total score {sum(score(w) for w in found)}")
    for word in ranked[:15]:
        print(f"  {word:<10} {score(word)} pts  path={found[word]}")
