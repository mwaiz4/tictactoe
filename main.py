import time
import json
import pygame
from pygame.locals import *
import sys
import random
# intialize pygame
pygame.init()
# colours and stuff
global clickcount
clickcount = 0
Running = True
Start = False
global twoP
twoP = False
width = 900
height = 600
bgcolour = (139, 131, 120)
black = (0, 0, 0)
green = (0, 255, 20)
global arrowhead
global downcount
downcount = 0
arrowhead = height/2 - 30
xo = 'x'
row = None
col = None
winner = None
draw = False
player1name = "Player 1"
player2name = "Player 2"
records = {}
RECORDS_FILE = "records.json"
board = [[None]*3, [None]*3, [None]*3 ]
font = pygame.font.SysFont(None, 50)
text = font.render(" Player one's turn", True, black)
# images
x_img = pygame.image.load('cross.png')
x_img = pygame.transform.scale(x_img, (50, 50))
y_img = pygame.image.load('tick.png')
y_img = pygame.transform.scale(y_img, (50, 50))
icon = pygame.image.load('tic-tac-toe.png')

#screen
screen = pygame.display.set_mode((width, height))

#music
bgm = pygame.mixer.music.load('bgm.mp3')
pygame.mixer.music.play(-1)


def menuScreen():
    global arrowhead
    global downcount
    global Running
    global Start, twoP
    twoP = False
    screen.fill(bgcolour)
    font = pygame.font.SysFont(None, 100)
    menu = pygame.image.load('menu.png')
    menu = pygame.transform.scale(menu, (900, 600))
    screen.blit(menu, (0, 0))
    arrow = pygame.image.load('arrow.png')
    arrow = pygame.transform.scale(arrow, (50, 50))
    screen.blit(arrow, (width/2-250, arrowhead))   
    for event in pygame.event.get():
            if event.type == KEYDOWN:
                if event.key == K_BACKSPACE:
                    Running = False
                elif event.key == K_DOWN and downcount < 3:
                    arrowhead = arrowhead + 70
                    downcount += 1
                elif event.key == K_DOWN and downcount == 3:
                    arrowhead = height/2 - 30
                    downcount = 0
                elif event.key == K_UP and downcount > 0:
                    arrowhead = arrowhead - 70
                    downcount -= 1
                elif event.key == K_UP and downcount <= 0:
                    arrowhead = height/2 - 30
                    downcount = 0                                
                elif downcount == 1 and event.key == K_RETURN:
                    Start = True
                    twoP = True
                elif downcount == 0 and event.key == K_RETURN:
                    Start = True
                elif downcount == 2 and event.key == K_RETURN:
                    playerRecords()
                elif downcount == 3 and event.key == K_RETURN:
                    settings()
                
                    
            
    pygame.display.update()

def drawBoard():
    for i in range(3):
        for j in range(3):
            board[i][j] = 'z'

    pygame.display.flip()
    # Title etc
    pygame.display.set_caption("Tic Tac Toe")

    pygame.display.set_icon(icon)
    # lines
    pygame.display.update()

    screen.fill(bgcolour)

    # Vertical line 1
    pygame.draw.line(screen, black, (width / 3, height / 10), (width / 3, height - height / 10), 10)
    # Vertical line 2
    pygame.draw.line(screen, black, (width / 3 * 2, height / 10), (width / 3 * 2, height - height / 10), 10)
    # Horizontal line 1
    pygame.draw.line(screen, black, (width / 8, height / 3), (width - width / 8, height / 3), 10)
    # Horizontal line 2
    pygame.draw.line(screen, black, (width / 8, height / 3 * 2), (width - width / 8, height / 3 * 2), 10)

    screen.blit(text, (width / 3, height - 40))
    pygame.display.update()


def computerMove():
    global xo, row, col, clickcount, winner
    row = random.randint(1, 3)
    col = random.randint(1, 3)
    if board[row-1][col-1] == 'z':
        board[row-1][col-1] = xo
        print(xo)
        clickcount = clickcount + 1
        if xo == 'x':
            screen.blit(x_img, (width/3*row - width/6, height/3*col - height/6))
            xo = 'o'


        elif xo == 'o' or xo == None:
            screen.blit(y_img, (width/3*row - width/6, height/3*col - height/6))
            xo = 'x'
            
                
    elif board[row-1][col-1] != 'z':
        computerMove()

def loadRecords():
    # Load the saved win/loss/draw records from disk, keyed by player name.
    global records
    try:
        with open(RECORDS_FILE, 'r') as f:
            records = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        records = {}


def saveRecords():
    with open(RECORDS_FILE, 'w') as f:
        json.dump(records, f, indent=4)


def recordResult(name, result):
    # result is one of 'wins', 'losses', 'draws'
    if name not in records:
        records[name] = {"wins": 0, "losses": 0, "draws": 0}
    records[name][result] += 1
    saveRecords()


def playerRecords():
    # This function shows the stored record of previous players. For each unique
    # name it lists the number of wins, losses and draws kept across sessions.
    global Running
    loadRecords()
    titlefont = pygame.font.SysFont(None, 70)
    rowfont = pygame.font.SysFont(None, 45)
    cols = [60, 380, 540, 720]
    headers = ["Name", "Wins", "Losses", "Draws"]

    viewing = True
    while viewing:
        screen.fill(bgcolour)
        title = titlefont.render("Player Records", True, black)
        screen.blit(title, (width / 2 - title.get_width() / 2, 30))

        for x, h in zip(cols, headers):
            screen.blit(rowfont.render(h, True, black), (x, 120))

        y = 180
        if not records:
            screen.blit(rowfont.render("No records yet.", True, black), (60, y))
        else:
            for name, r in records.items():
                values = [name[:14], str(r.get("wins", 0)),
                          str(r.get("losses", 0)), str(r.get("draws", 0))]
                for x, v in zip(cols, values):
                    screen.blit(rowfont.render(v, True, black), (x, y))
                y += 50

        hint = rowfont.render("Press BACKSPACE to return", True, green)
        screen.blit(hint, (60, height - 60))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Running = False
                viewing = False
            elif event.type == KEYDOWN and event.key == K_BACKSPACE:
                viewing = False


def checkwinner():
    global xo, row, col, clickcount, winner
    # Build the eight winning lines (3 rows, 3 columns, 2 diagonals). Each line
    # is checked against its own three cells only, so an empty cell can never be
    # counted as part of a win.
    lines = []
    for i in range(3):
        lines.append((board[i][0], board[i][1], board[i][2]))   # rows
        lines.append((board[0][i], board[1][i], board[2][i]))   # columns
    lines.append((board[0][0], board[1][1], board[2][2]))       # main diagonal
    lines.append((board[2][0], board[1][1], board[0][2]))       # anti-diagonal

    for a, b, c in lines:
        if a != 'z' and a == b == c:
            if xo == 'o':
                winner = 1
                print("Winner : Player 1")
                message()
            elif xo == 'x':
                winner = 2
                print("Winner : Player 2")
                message()
            return

def drawSoundIcon(x, y):
    # A small speaker drawn with primitives so no extra image file is needed.
    pygame.draw.rect(screen, black, (x, y + 10, 12, 20))
    pygame.draw.polygon(screen, black, [(x + 12, y + 10), (x + 30, y), (x + 30, y + 40), (x + 12, y + 30)])
    pygame.draw.arc(screen, black, (x + 30, y, 24, 40), -1, 1, 3)


def drawPlayerIcon(x, y):
    # Two simple person shapes for the player settings option.
    for offset in (0, 26):
        pygame.draw.circle(screen, black, (x + offset + 6, y + 8), 8)
        pygame.draw.ellipse(screen, black, (x + offset - 4, y + 18, 20, 22))


def settings():
    # Settings screen with two options, each with an icon: Sound and Players.
    # Sound lets you adjust the music volume with the left/right arrow keys.
    # Players lets you rename player 1 and player 2.
    global Running, player1name, player2name
    titlefont = pygame.font.SysFont(None, 80)
    optfont = pygame.font.SysFont(None, 55)
    hintfont = pygame.font.SysFont(None, 35)

    state = "menu"   # "menu", "sound" or "players"
    selected = 0     # 0 = Sound, 1 = Players
    editing = 0      # which name field is active in the players screen
    name1 = player1name
    name2 = player2name

    insettings = True
    while insettings:
        screen.fill(bgcolour)
        title = titlefont.render("Settings", True, black)
        screen.blit(title, (width / 2 - title.get_width() / 2, 30))

        if state == "menu":
            drawSoundIcon(width / 2 - 220, 195)
            drawPlayerIcon(width / 2 - 215, 295)
            sound = optfont.render("Sound", True, green if selected == 0 else black)
            players = optfont.render("Players", True, green if selected == 1 else black)
            screen.blit(sound, (width / 2 - 150, 190))
            screen.blit(players, (width / 2 - 150, 290))
            hint = hintfont.render("UP/DOWN to choose, ENTER to open, BACKSPACE to go back", True, black)
            screen.blit(hint, (60, height - 50))

        elif state == "sound":
            volume = pygame.mixer.music.get_volume()
            label = optfont.render("Volume", True, black)
            screen.blit(label, (width / 2 - label.get_width() / 2, 150))
            pygame.draw.rect(screen, black, (width / 2 - 200, 250, 400, 30), 2)
            pygame.draw.rect(screen, green, (width / 2 - 200, 250, int(400 * volume), 30))
            pct = optfont.render(str(int(volume * 100)) + "%", True, black)
            screen.blit(pct, (width / 2 - pct.get_width() / 2, 300))
            hint = hintfont.render("LEFT/RIGHT to adjust, BACKSPACE to go back", True, black)
            screen.blit(hint, (60, height - 50))

        elif state == "players":
            label1 = optfont.render("Player 1: " + name1, True, green if editing == 0 else black)
            label2 = optfont.render("Player 2: " + name2, True, green if editing == 1 else black)
            screen.blit(label1, (80, 190))
            screen.blit(label2, (80, 290))
            hint = hintfont.render("Type to rename, UP/DOWN to switch, ENTER to save", True, black)
            screen.blit(hint, (60, height - 50))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Running = False
                insettings = False

            elif event.type == KEYDOWN:
                if state == "menu":
                    if event.key == K_DOWN:
                        selected = (selected + 1) % 2
                    elif event.key == K_UP:
                        selected = (selected - 1) % 2
                    elif event.key == K_RETURN:
                        state = "sound" if selected == 0 else "players"
                    elif event.key == K_BACKSPACE:
                        insettings = False

                elif state == "sound":
                    volume = pygame.mixer.music.get_volume()
                    if event.key == K_RIGHT:
                        pygame.mixer.music.set_volume(min(1.0, volume + 0.1))
                    elif event.key == K_LEFT:
                        pygame.mixer.music.set_volume(max(0.0, volume - 0.1))
                    elif event.key == K_BACKSPACE:
                        state = "menu"

                elif state == "players":
                    if event.key == K_UP or event.key == K_DOWN:
                        editing = (editing + 1) % 2
                    elif event.key == K_RETURN:
                        player1name = name1 if name1 else "Player 1"
                        player2name = name2 if name2 else "Player 2"
                        state = "menu"
                    elif event.key == K_BACKSPACE:
                        if editing == 0:
                            name1 = name1[:-1]
                        else:
                            name2 = name2[:-1]
                    elif event.unicode and event.unicode.isprintable():
                        if editing == 0 and len(name1) < 14:
                            name1 += event.unicode
                        elif editing == 1 and len(name2) < 14:
                            name2 += event.unicode


def mouseclick():
    checkwinner()
    global xo, row, col, clickcount
    x, y = pygame.mouse.get_pos()
    if x < width / 3:
        x = width / 3 - 100
        row = 1
    elif x < width - width / 3:
        x = width/2 - 20
        row = 2
    else:
        x = width- width/3 + 50
        row = 3

    if y < height/3:
        y = height/6
        col = 1
    elif y < height-height/3:
        y = height/2
        col = 2
    else:
        y = height-150
        col = 3

    checkwinner()

    if board[row-1][col-1] == 'z':
        board[row-1][col-1] = xo
        print(xo)
        clickcount = clickcount + 1
        if xo == 'x':
            screen.blit(x_img, (x, y))
            xo = 'o'
        elif xo == 'o' or xo == None:
            screen.blit(y_img, (x, y))
            xo = 'x'

    message()

def win():
    global q

def message():
    global message1, text, xo, clickcount
    if winner is not None or draw:
        message1 = ""
    elif xo == 'x':
        message1 = " Player one's turn"
    else:
        message1 = " Player two's turn"

    if winner == 1:
        winmessage = "Player 1 has won"
    elif winner == 2:
        winmessage = "Player 2 has won"
    elif draw:
        winmessage = "Game drawn!"
    else:
        winmessage = ""


    font = pygame.font.SysFont(None, 50)
    pygame.draw.rect(screen, bgcolour, (width/3, height-40, 400, 200))
    text = font.render(message1, True, black)
    textWin = font.render(winmessage, True, green)
    clicks = font.render(str(clickcount), True, black)
    screen.blit(text, (width/3, height-40))
    screen.blit(textWin, (width/3, 50))
    pygame.draw.rect(screen, bgcolour, (0,0,50,50))
    screen.blit(clicks, (0,0))
    pygame.display.update()



# Keep the window running
loadRecords()
while Running and not Start:
    menuScreen()

if Start == True:
    drawBoard()
while Running and Start:
    message()
    checkwinner()
    # A full board with no winner is a draw.
    if winner is None and not draw and clickcount == 9:
        draw = True
        message()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.MOUSEBUTTONDOWN and winner is None and not draw:
            mouseclick()
            if not twoP and winner is None and clickcount < 9:
                computerMove()

pygame.display.update()

if winner is not None or draw:
    pygame.display.update()
    if winner == 1:
        recordResult(player1name, "wins")
        recordResult(player2name, "losses")
    elif winner == 2:
        recordResult(player2name, "wins")
        recordResult(player1name, "losses")
    elif draw:
        recordResult(player1name, "draws")
        recordResult(player2name, "draws")
    time.sleep(5)
    Running = False
