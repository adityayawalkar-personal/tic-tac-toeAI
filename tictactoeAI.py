import pygame
import sys
import random
import copy

# --- Constants ---
WIDTH, HEIGHT = 600, 750
BOARD_SIZE = 600
LINE_WIDTH = 10
WIN_LINE_WIDTH = 12

# Dynamic Constants (Will be set by set_board_size)
BOARD_ROWS = 3
BOARD_COLS = 3
SQUARE_SIZE = BOARD_SIZE // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 12
CROSS_WIDTH = 20
SPACE = SQUARE_SIZE // 4

# AI Settings
AI_DIFFICULTY = 0.75
MAX_DEPTH = float('inf')

# Colors (R, G, B)
# Custom Background Color (hex #878e88)
CUSTOM_GREY_GREEN = (135, 142, 136)

MAIN_BG = CUSTOM_GREY_GREEN  # This will be the main background for menus and outside board area
PURE_WHITE = (247, 203, 21)  # For the playing board area

# Base Colors
DARK_GREY = (45, 45, 45)  # For X's and dark text
LINE_COLOR = (37, 141, 132)  # Strong Teal for board lines and O's
CROSS_COLOR = DARK_GREY  # X Color
CIRCLE_COLOR = LINE_COLOR  # O Color (Teal)
SHADOW_COLOR = (0, 0, 0, 40)  # Reduced soft black shadow for depth (alpha 80 -> 40)
TEXT_COLOR_DARK = DARK_GREY  # Dark text color for menus/status

# UI specific colors
BOARD_AREA_BG = PURE_WHITE  # Making the board area pure white for piece visibility
BUTTON_BASE_COLOR = LINE_COLOR
BUTTON_HOVER_COLOR = (80, 190, 180)
BUTTON_TEXT_COLOR = (255, 255, 255)
STATUS_BAR_BG = CUSTOM_GREY_GREEN  # Status bar also uses the custom background color

# --- Initialization ---
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic Tac Toe vs AI')

# Attempt to load a modern font, fallback to system default
try:
    font_large = pygame.font.Font(pygame.font.match_font('montserratbold') or None, 60)
    font_medium = pygame.font.Font(pygame.font.match_font('montserratbold') or None, 40)
    font_small = pygame.font.Font(pygame.font.match_font('montserrat') or None, 25)
except:
    font_large = pygame.font.SysFont('Arial', 60, bold=True)
    font_medium = pygame.font.SysFont('Arial', 40, bold=True)
    font_small = pygame.font.SysFont('Arial', 25)

# --- Global Variables ---
board = []
ai_player = 2
human_player = 1
current_player = 1
game_state = "MENU_SIDE"  # MENU_SIDE, MENU_SIZE, PLAYING, GAME_OVER
winner = None  # 0 = Draw, 1 = P1, 2 = P2


# --- UI Components ---
class Button:
    def __init__(self, text, x, y, width, height, action=None, color=BUTTON_BASE_COLOR):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.action = action
        self.base_color = color

        # Adjust hover color based on base color for good contrast
        if color == CROSS_COLOR:  # Dark Grey button
            self.hover_color = (color[0] + 20, color[1] + 20, color[2] + 20)
        elif color == LINE_COLOR:  # Teal button
            self.hover_color = (color[0] + 40, color[1] + 40, color[2] + 40)
        else:  # Default case
            self.hover_color = (color[0] + 20, color[1] + 20, color[2] + 20)

        self.is_hovered = False
        self.border_radius = 15

    def draw(self, surface):
        current_color = self.hover_color if self.is_hovered else self.base_color

        # Draw soft shadow (Reduced offset and alpha)
        shadow_rect = self.rect.copy()
        shadow_rect.x += 2  # Reduced offset
        shadow_rect.y += 2  # Reduced offset
        shadow_surf = pygame.Surface(shadow_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(shadow_surf, (0, 0, 0, 40), (0, 0, shadow_rect.width, shadow_rect.height),
                         border_radius=self.border_radius)  # Reduced alpha
        surface.blit(shadow_surf, (self.rect.x + 2, self.rect.y + 2))  # Reduced offset

        # Main button background
        pygame.draw.rect(surface, current_color, self.rect, border_radius=self.border_radius)

        # Subtle highlight for "pop"
        pygame.draw.rect(surface, (255, 255, 255, 50), self.rect, border_radius=self.border_radius, width=2)

        # Determine text color (White for Teal buttons, Yellow for Dark Grey button for contrast)
        txt_color = BUTTON_TEXT_COLOR if self.base_color != CROSS_COLOR else MAIN_BG

        text_surf = font_small.render(self.text, True, txt_color)
        text_rect = text_surf.get_rect(center=self.rect.center)

        # Text shadow (Reduced offset)
        text_shadow_surf = font_small.render(self.text, True, (0, 0, 0, 80))  # Slightly darker shadow for readability
        surface.blit(text_shadow_surf, (text_rect.x + 1, text_rect.y + 1))
        surface.blit(text_surf, text_rect)

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)

    def check_click(self, pos):
        if self.rect.collidepoint(pos) and self.action:
            self.action()


# --- Game Logic Functions (omitted, no changes) ---
def set_board_size(rows, cols):
    global BOARD_ROWS, BOARD_COLS, SQUARE_SIZE, CIRCLE_RADIUS, CIRCLE_WIDTH, CROSS_WIDTH, SPACE, MAX_DEPTH
    BOARD_ROWS = rows
    BOARD_COLS = cols
    SQUARE_SIZE = BOARD_SIZE // BOARD_COLS
    CIRCLE_RADIUS = SQUARE_SIZE // 3
    CIRCLE_WIDTH = max(5, int(SQUARE_SIZE * 0.1))
    CROSS_WIDTH = max(8, int(SQUARE_SIZE * 0.15))
    SPACE = SQUARE_SIZE // 4

    if rows == 3:
        MAX_DEPTH = float('inf')
    elif rows == 4:
        MAX_DEPTH = 3
    else:
        MAX_DEPTH = 2


def reset_game(start_player=1):
    global board, current_player, winner, game_state
    board = [[0] * BOARD_COLS for _ in range(BOARD_ROWS)]
    current_player = start_player
    winner = None
    game_state = "PLAYING"


def mark_square(row, col, player):
    board[row][col] = player


def available_square(row, col):
    if 0 <= row < BOARD_ROWS and 0 <= col < BOARD_COLS:
        return board[row][col] == 0
    return False


def is_board_full(check_board=None):
    if check_board is None: check_board = board
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if check_board[row][col] == 0: return False
    return True


def check_win(player, check_board=None):
    if check_board is None: check_board = board

    for r in range(BOARD_ROWS):
        if all(check_board[r][c] == player for c in range(BOARD_COLS)):
            return True

    for c in range(BOARD_COLS):
        if all(check_board[r][c] == player for r in range(BOARD_ROWS)):
            return True

    if BOARD_ROWS == BOARD_COLS and all(check_board[i][i] == player for i in range(BOARD_ROWS)):
        return True

    if BOARD_ROWS == BOARD_COLS and all(check_board[i][BOARD_COLS - 1 - i] == player for i in range(BOARD_ROWS)):
        return True

    return False


def get_winning_line_coords(player):
    for col in range(BOARD_COLS):
        if all(board[row][col] == player for row in range(BOARD_ROWS)):
            posX = col * SQUARE_SIZE + SQUARE_SIZE // 2
            return (posX, 15), (posX, BOARD_SIZE - 15)
    for row in range(BOARD_ROWS):
        if all(board[row][col] == player for col in range(BOARD_COLS)):
            posY = row * SQUARE_SIZE + SQUARE_SIZE // 2
            return (15, posY), (BOARD_SIZE - 15, posY)
    if BOARD_ROWS == BOARD_COLS:
        if all(board[i][i] == player for i in range(BOARD_ROWS)):
            return (15, 15), (BOARD_SIZE - 15, BOARD_SIZE - 15)
        if all(board[i][BOARD_ROWS - 1 - i] == player for i in range(BOARD_ROWS)):
            return (15, BOARD_SIZE - 15), (BOARD_SIZE - 15, 15)
    return None, None


def evaluate_board(check_board):
    score = 0

    def score_line(line):
        s = 0
        ai_count = line.count(ai_player)
        human_count = line.count(human_player)

        if ai_count > 0 and human_count == 0:
            s += (10 ** ai_count)
        elif human_count > 0 and ai_count == 0:
            s -= (10 ** human_count)
        return s

    for row in check_board:
        score += score_line(row)

    for col in range(BOARD_COLS):
        line = [check_board[row][col] for row in range(BOARD_ROWS)]
        score += score_line(line)

    if BOARD_ROWS == BOARD_COLS:
        line1 = [check_board[i][i] for i in range(BOARD_ROWS)]
        score += score_line(line1)
        line2 = [check_board[i][BOARD_COLS - 1 - i] for i in range(BOARD_ROWS)]
        score += score_line(line2)

    return score


def minimax(minimax_board, depth, alpha, beta, is_maximizing):
    if check_win(ai_player, minimax_board): return 10000 - depth
    if check_win(human_player, minimax_board): return -10000 + depth
    if is_board_full(minimax_board): return 0

    if MAX_DEPTH != float('inf') and depth >= MAX_DEPTH:
        return evaluate_board(minimax_board)

    if is_maximizing:
        max_eval = -float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = ai_player
                    eval = minimax(minimax_board, depth + 1, alpha, beta, False)
                    minimax_board[row][col] = 0
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha: break
        return max_eval
    else:
        min_eval = float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = human_player
                    eval = minimax(minimax_board, depth + 1, alpha, beta, True)
                    minimax_board[row][col] = 0
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha: break
        return min_eval


def ai_move():
    if random.random() > AI_DIFFICULTY:
        available_moves = []
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if board[row][col] == 0:
                    available_moves.append((row, col))
        if available_moves:
            move = random.choice(available_moves)
            mark_square(move[0], move[1], ai_player)
            return

    best_score = -float('inf')
    best_moves = []

    empty_cells = sum(row.count(0) for row in board)
    total_cells = BOARD_ROWS * BOARD_COLS
    if empty_cells == total_cells:
        center_row, center_col = BOARD_ROWS // 2, BOARD_COLS // 2
        if available_square(center_row, center_col):
            mark_square(center_row, center_col, ai_player)
            return

    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                board[row][col] = ai_player
                score = minimax(board, 0, -float('inf'), float('inf'), False)
                board[row][col] = 0

                if score > best_score:
                    best_score = score
                    best_moves = [(row, col)]
                elif score == best_score:
                    best_moves.append((row, col))

    if best_moves:
        move = random.choice(best_moves)
        mark_square(move[0], move[1], ai_player)
    else:
        available_moves = []
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if board[row][col] == 0:
                    available_moves.append((row, col))
        if available_moves:
            move = random.choice(available_moves)
            mark_square(move[0], move[1], ai_player)


# --- Drawing Functions ---

def draw_solid_background():
    # Fill the entire window with the custom grey-green background color
    screen.fill(MAIN_BG)

    # Draw a pure white background for the board area (top 600px)
    board_rect = pygame.Rect(0, 0, WIDTH, BOARD_SIZE)
    pygame.draw.rect(screen, BOARD_AREA_BG, board_rect)


def draw_lines():
    # Horizontal lines
    for i in range(1, BOARD_ROWS):
        pygame.draw.line(screen, LINE_COLOR, (0, i * SQUARE_SIZE), (WIDTH, i * SQUARE_SIZE), LINE_WIDTH)
    # Vertical lines
    for i in range(1, BOARD_COLS):
        pygame.draw.line(screen, LINE_COLOR, (i * SQUARE_SIZE, 0), (i * SQUARE_SIZE, BOARD_SIZE), LINE_WIDTH)


def draw_x(row, col, color=CROSS_COLOR, alpha=255, offset=0):
    start_desc = (col * SQUARE_SIZE + SPACE + offset, row * SQUARE_SIZE + SPACE + offset)
    end_desc = (col * SQUARE_SIZE + SQUARE_SIZE - SPACE + offset, row * SQUARE_SIZE + SQUARE_SIZE - SPACE + offset)
    start_asc = (col * SQUARE_SIZE + SPACE + offset, row * SQUARE_SIZE + SQUARE_SIZE - SPACE + offset)
    end_asc = (col * SQUARE_SIZE + SQUARE_SIZE - SPACE + offset, row * SQUARE_SIZE + SPACE + offset)

    surf = pygame.Surface((WIDTH, BOARD_SIZE), pygame.SRCALPHA)
    transparent_color = (*color[:3], alpha)

    pygame.draw.line(surf, transparent_color, start_desc, end_desc, CROSS_WIDTH)
    pygame.draw.line(surf, transparent_color, start_asc, end_asc, CROSS_WIDTH)

    screen.blit(surf, (0, 0))


def draw_o(row, col, color=CIRCLE_COLOR, alpha=255, offset=0):
    center = (int(col * SQUARE_SIZE + SQUARE_SIZE // 2) + offset, int(row * SQUARE_SIZE + SQUARE_SIZE // 2) + offset)

    surf = pygame.Surface((WIDTH, BOARD_SIZE), pygame.SRCALPHA)
    transparent_color = (*color[:3], alpha)

    # O is drawn as a thick outline
    pygame.draw.circle(surf, transparent_color, center, CIRCLE_RADIUS, CIRCLE_WIDTH)
    # Fill the inside of the O with the board background color for a cutout effect
    pygame.draw.circle(surf, BOARD_AREA_BG, center, CIRCLE_RADIUS - CIRCLE_WIDTH, 0)

    screen.blit(surf, (0, 0))


def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            # Draw X (Reduced shadow offset and alpha)
            if board[row][col] == 1:
                draw_x(row, col, DARK_GREY, alpha=100, offset=2)  # Alpha 150 -> 100, offset 4 -> 2
                draw_x(row, col, CROSS_COLOR)  # Main
            # Draw O (Reduced shadow offset and alpha)
            elif board[row][col] == 2:
                draw_o(row, col, (0, 0, 0), alpha=100, offset=2)  # Alpha 150 -> 100, offset 4 -> 2
                draw_o(row, col, CIRCLE_COLOR)  # Main


def draw_preview(row, col, player):
    color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
    # Subtle preview (alpha=60, no change as it's already subtle)
    if player == 1:
        draw_x(row, col, color, alpha=60)
    else:
        draw_o(row, col, color, alpha=60)


def draw_winning_line(player):
    start, end = get_winning_line_coords(player)
    if start and end:
        # Subtle shadow for win line (Reduced offset and alpha)
        shadow_surf = pygame.Surface((WIDTH, BOARD_SIZE), pygame.SRCALPHA)
        pygame.draw.line(shadow_surf, (0, 0, 0, 40), (start[0] + 2, start[1] + 2), (end[0] + 2, end[1] + 2),
                         WIN_LINE_WIDTH + 2)  # Alpha 80 -> 40, offset 4 -> 2
        screen.blit(shadow_surf, (0, 0))

        color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
        pygame.draw.line(screen, color, start, end, WIN_LINE_WIDTH)


def draw_status_bar(message):
    rect = pygame.Rect(0, BOARD_SIZE, WIDTH, HEIGHT - BOARD_SIZE)
    pygame.draw.rect(screen, STATUS_BAR_BG, rect)  # Solid background for status bar

    text = font_small.render(message, True, TEXT_COLOR_DARK)
    text_rect = text.get_rect(center=rect.center)

    # Text shadow for status bar (Reduced offset and alpha)
    text_shadow_surf = font_small.render(message, True, (0, 0, 0, 20))  # Alpha from 30 -> 20
    screen.blit(text_shadow_surf, (text_rect.x + 1, text_rect.y + 1))
    screen.blit(text, text_rect)


# --- Menu & States (omitted, no changes in logic) ---
def set_side_x():
    global human_player, ai_player, game_state
    human_player = 1
    ai_player = 2
    game_state = "MENU_SIZE"


def set_side_o():
    global human_player, ai_player, game_state
    human_player = 2
    ai_player = 1
    game_state = "MENU_SIZE"


def set_size_3():
    set_board_size(3, 3)
    reset_game(start_player=1)


def set_size_4():
    set_board_size(4, 4)
    reset_game(start_player=1)


def set_size_5():
    set_board_size(5, 5)
    reset_game(start_player=1)


def restart_action():
    reset_game(start_player=1)


def switch_side_action():
    global human_player, ai_player
    human_player, ai_player = ai_player, human_player
    reset_game(start_player=1)


def back_to_menu_action():
    global game_state
    game_state = "MENU_SIDE"


def quit_action():
    pygame.quit()
    sys.exit()


# Buttons
# Side Menu
btn_play_x = Button("Play as X", WIDTH // 2 - 100, HEIGHT // 2 - 60, 200, 50, set_side_x,
                    color=CROSS_COLOR)  # X button is dark gray
btn_play_o = Button("Play as O", WIDTH // 2 - 100, HEIGHT // 2 + 20, 200, 50, set_side_o,
                    color=LINE_COLOR)  # O button is teal

# Size Menu
btn_size_3 = Button("3 x 3", WIDTH // 2 - 100, HEIGHT // 2 - 80, 200, 50, set_size_3)
btn_size_4 = Button("4 x 4", WIDTH // 2 - 100, HEIGHT // 2, 200, 50, set_size_4)
btn_size_5 = Button("5 x 5", WIDTH // 2 - 100, HEIGHT // 2 + 80, 200, 50, set_size_5)

# Game Over Buttons
btn_restart = Button("Play Again", WIDTH // 2 - 150, HEIGHT // 2 - 40, 300, 50, restart_action)
btn_switch = Button("Switch Sides", WIDTH // 2 - 150, HEIGHT // 2 + 30, 300, 50, switch_side_action)
btn_new_game = Button("New Game", WIDTH // 2 - 150, HEIGHT // 2 + 100, 300, 50, back_to_menu_action)
btn_quit_game_over = Button("Quit Game", WIDTH // 2 - 100, HEIGHT // 2 + 170, 200, 40, quit_action)


def draw_menu_template(title_text, subtitle_text=None):
    draw_solid_background()  # Ensure custom background is drawn
    title = font_large.render(title_text, True, DARK_GREY)

    # Title shadow (Reduced offset and alpha)
    screen.blit(font_large.render(title_text, True, (0, 0, 0, 80)),
                (WIDTH // 2 - title.get_width() // 2 + 2, HEIGHT // 4 + 2))  # Offset 3 -> 2
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 4))

    if subtitle_text:
        subtitle = font_small.render(subtitle_text, True, LINE_COLOR)
        # Subtitle shadow (Reduced offset and alpha)
        screen.blit(font_small.render(subtitle_text, True, (0, 0, 0, 80)),
                    (WIDTH // 2 - subtitle.get_width() // 2 + 1, HEIGHT // 4 + 70 + 1))  # Offset 2 -> 1
        screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, HEIGHT // 4 + 70))


def draw_side_menu():
    draw_menu_template("TIC TAC TOE", "Choose Side")
    btn_play_x.draw(screen)
    btn_play_o.draw(screen)


def draw_size_menu():
    draw_menu_template("BOARD SIZE")
    btn_size_3.draw(screen)
    btn_size_4.draw(screen)
    btn_size_5.draw(screen)


def draw_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    msg = "Draw!"
    if winner == 1: msg = "X Wins!"
    if winner == 2: msg = "O Wins!"

    # Pop-up panel background
    panel_rect = pygame.Rect(WIDTH // 2 - 190, HEIGHT // 2 - 140, 380, 400)

    # Panel shadow (Reduced offset and alpha)
    shadow_rect = panel_rect.copy()
    shadow_rect.x += 4  # Offset 8 -> 4
    shadow_rect.y += 4  # Offset 8 -> 4
    pygame.draw.rect(screen, (0, 0, 0, 80), shadow_rect, border_radius=25)  # Alpha 150 -> 80

    pygame.draw.rect(screen, PURE_WHITE, panel_rect, border_radius=25)  # White panel background
    pygame.draw.rect(screen, LINE_COLOR, panel_rect, 3, border_radius=25)  # Teal border

    text = font_medium.render(msg, True, DARK_GREY)
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))

    # Win message (Reduced offset and alpha)
    screen.blit(font_medium.render(msg, True, (0, 0, 0, 80)), (rect.x + 1, rect.y + 1))  # Offset 2 -> 1
    screen.blit(text, rect)

    btn_restart.draw(screen)
    btn_switch.draw(screen)
    btn_new_game.draw(screen)
    btn_quit_game_over.draw(screen)


# --- Main Loop ---
set_board_size(3, 3)
reset_game()
game_state = "MENU_SIDE"

while True:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == "MENU_SIDE":
                btn_play_x.check_click(event.pos)
                btn_play_o.check_click(event.pos)
            elif game_state == "MENU_SIZE":
                btn_size_3.check_click(event.pos)
                btn_size_4.check_click(event.pos)
                btn_size_5.check_click(event.pos)
            elif game_state == "PLAYING":
                if event.pos[1] < BOARD_SIZE:
                    row = event.pos[1] // SQUARE_SIZE
                    col = event.pos[0] // SQUARE_SIZE
                    if available_square(row, col) and current_player == human_player:
                        mark_square(row, col, human_player)
                        if check_win(human_player):
                            winner = human_player
                            game_state = "GAME_OVER"
                        elif is_board_full():
                            winner = 0
                            game_state = "GAME_OVER"
                        else:
                            current_player = ai_player
            elif game_state == "GAME_OVER":
                btn_restart.check_click(event.pos)
                btn_switch.check_click(event.pos)
                btn_new_game.check_click(event.pos)
                btn_quit_game_over.check_click(event.pos)

    # --- Update & Draw ---
    if game_state == "MENU_SIDE":
        btn_play_x.check_hover(mouse_pos)
        btn_play_o.check_hover(mouse_pos)
        draw_side_menu()

    elif game_state == "MENU_SIZE":
        btn_size_3.check_hover(mouse_pos)
        btn_size_4.check_hover(mouse_pos)
        btn_size_5.check_hover(mouse_pos)
        draw_size_menu()

    elif game_state == "PLAYING":
        draw_solid_background()  # Custom Grey-Green for margin, White for board
        draw_lines()
        draw_figures()

        # Draw hover preview
        if current_player == human_player:
            if mouse_pos[1] < BOARD_SIZE:
                h_row = mouse_pos[1] // SQUARE_SIZE
                h_col = mouse_pos[0] // SQUARE_SIZE
                if 0 <= h_row < BOARD_ROWS and 0 <= h_col < BOARD_COLS:
                    if available_square(h_row, h_col):
                        draw_preview(h_row, h_col, human_player)

        status_msg = f"Your Turn ({'X' if human_player == 1 else 'O'})"
        if current_player == ai_player:
            status_msg = f"AI ({'X' if ai_player == 1 else 'O'}) is thinking..."

        draw_status_bar(status_msg)

        # AI Turn Logic
        if current_player == ai_player and game_state == "PLAYING":
            pygame.display.update()
            pygame.time.wait(400)
            ai_move()
            if check_win(ai_player):
                winner = ai_player
                game_state = "GAME_OVER"
            elif is_board_full():
                winner = 0
                game_state = "GAME_OVER"
            else:
                current_player = human_player

    elif game_state == "GAME_OVER":
        # Redraw game state behind the overlay
        draw_solid_background()
        draw_lines()
        draw_figures()
        if winner:
            draw_winning_line(winner)

        btn_restart.check_hover(mouse_pos)
        btn_switch.check_hover(mouse_pos)
        btn_new_game.check_hover(mouse_pos)
        btn_quit_game_over.check_hover(mouse_pos)
        draw_game_over()

    pygame.display.update()