import streamlit as st
from dataclasses import dataclass
from typing import List, Tuple, Set
import random

st.set_page_config(page_title="N-Queens Ultimate", page_icon="♛", layout="wide")

# Initialize theme in session state
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

def get_theme_styles():
    """Return CSS styles based on current theme"""
    if st.session_state.theme == "light":
        return {
            "bg_primary": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "bg_secondary": "#ffffff",
            "bg_page": "linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)",
            "text_primary": "#1a1a2e",
            "text_secondary": "#4a4a6a",
            "card_bg": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "card_complete": "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
            "board_light": "#f0d9b5",
            "board_dark": "#b58863",
            "board_border": "#8b4513",
            "correct_color": "#22c55e",
            "wrong_color": "#ef4444",
            "blocked_color": "#374151",
            "strike_bg": "linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%)",
            "success_bg": "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
            "fail_bg": "linear-gradient(135deg, #c0392b 0%, #e74c3c 100%)",
            "hint_color": "#3b82f6",
            "btn_text_light": "#1a1a2e",
            "btn_text_dark": "#ffffff",
        }
    else:
        return {
            "bg_primary": "linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%)",
            "bg_secondary": "#1a1a2e",
            "bg_page": "linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%)",
            "text_primary": "#ffffff",
            "text_secondary": "#b8b8d1",
            "card_bg": "linear-gradient(135deg, #4776E6 0%, #8E54E9 100%)",
            "card_complete": "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
            "board_light": "#e8d5b7",
            "board_dark": "#a97a5a",
            "board_border": "#ffd700",
            "correct_color": "#00ff88",
            "wrong_color": "#ff4757",
            "blocked_color": "#2d2d44",
            "strike_bg": "linear-gradient(135deg, #eb3349 0%, #f45c43 100%)",
            "success_bg": "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
            "fail_bg": "linear-gradient(135deg, #c0392b 0%, #e74c3c 100%)",
            "hint_color": "#60a5fa",
            "btn_text_light": "#1a1a2e",
            "btn_text_dark": "#ffffff",
        }

theme = get_theme_styles()

# Difficulty colors: Beginner=Yellow, Intermediate=Orange, Difficult=Red
DIFFICULTY_COLORS = {
    "Beginner": "#eab308",      # Yellow
    "Intermediate": "#f97316",   # Orange
    "Difficult": "#ef4444"       # Red
}

# Hints per difficulty
HINTS_PER_DIFFICULTY = {
    "Beginner": 5,
    "Intermediate": 3,
    "Difficult": 1
}

st.markdown(f"""
<style>
    /* Main page background */
    .stApp {{
        background: {theme['bg_page']};
        min-height: 100vh;
    }}
    
    /* Main title styling */
    .main-title {{
        text-align: center;
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffd700 0%, #ff6b6b 50%, #c56cf0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 10px;
        text-shadow: 0 0 30px rgba(255, 215, 0, 0.3);
        letter-spacing: 2px;
    }}
    
    .subtitle {{
        text-align: center;
        color: {theme['text_secondary']};
        font-size: 1.2rem;
        margin-bottom: 30px;
    }}
    
    /* Level cards */
    .level-card {{
        background: {theme['card_bg']};
        border-radius: 20px;
        padding: 20px;
        color: white;
        text-align: center;
        margin-bottom: 15px;
        min-height: 180px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        border: 2px solid rgba(255,255,255,0.1);
        transition: all 0.3s ease;
    }}
    
    .level-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 15px 50px rgba(0,0,0,0.4);
    }}
    
    .complete-card {{
        background: {theme['card_complete']};
        border: 2px solid rgba(255,255,255,0.3);
    }}
    
    /* Strike counter */
    .strike-box {{
        background: {theme['strike_bg']};
        color: white;
        padding: 18px 30px;
        border-radius: 15px;
        text-align: center;
        font-size: 22px;
        font-weight: bold;
        margin: 15px 0;
        box-shadow: 0 8px 25px rgba(235, 51, 73, 0.4);
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 20px;
    }}
    
    .strike-hearts {{
        font-size: 28px;
        letter-spacing: 5px;
    }}
    
    /* Success/Fail boxes */
    .success-box {{
        background: {theme['success_bg']};
        color: white;
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        margin-top: 25px;
        box-shadow: 0 10px 40px rgba(17, 153, 142, 0.5);
        animation: pulse 2s infinite;
    }}
    
    .fail-box {{
        background: {theme['fail_bg']};
        color: white;
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        margin-top: 25px;
        box-shadow: 0 10px 40px rgba(192, 57, 43, 0.5);
    }}
    
    @keyframes pulse {{
        0% {{ box-shadow: 0 10px 40px rgba(17, 153, 142, 0.5); }}
        50% {{ box-shadow: 0 10px 60px rgba(17, 153, 142, 0.8); }}
        100% {{ box-shadow: 0 10px 40px rgba(17, 153, 142, 0.5); }}
    }}
    
    /* Board container */
    .board-container {{
        background: linear-gradient(135deg, #2d2d44 0%, #1a1a2e 100%);
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0 15px 50px rgba(0,0,0,0.5);
        border: 3px solid {theme['board_border']};
        margin: 20px auto;
        max-width: fit-content;
    }}
    
    /* Button styling */
    div[data-testid="stButton"] button {{
        border-radius: 8px !important;
        font-weight: bold !important;
        transition: all 0.2s ease !important;
    }}
    
    div[data-testid="stButton"] button:hover {{
        transform: scale(1.02);
        box-shadow: 0 5px 20px rgba(0,0,0,0.3);
    }}
    
    /* Theme toggle button */
    .theme-toggle {{
        position: fixed;
        top: 70px;
        right: 20px;
        z-index: 1000;
    }}
    
    /* Stats cards */
    .stats-container {{
        display: flex;
        justify-content: center;
        gap: 20px;
        margin: 20px 0;
        flex-wrap: wrap;
    }}
    
    .stat-card {{
        background: linear-gradient(135deg, #4776E6 0%, #8E54E9 100%);
        padding: 15px 30px;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 25px rgba(71, 118, 230, 0.3);
        min-width: 120px;
    }}
    
    .stat-value {{
        font-size: 28px;
        font-weight: bold;
    }}
    
    .stat-label {{
        font-size: 14px;
        opacity: 0.9;
    }}
    
    /* Progress bar */
    .progress-container {{
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 3px;
        margin: 15px 0;
    }}
    
    .progress-bar {{
        background: linear-gradient(90deg, #11998e 0%, #38ef7d 100%);
        height: 8px;
        border-radius: 8px;
        transition: width 0.5s ease;
    }}
    
    /* Metric styling override */
    [data-testid="stMetricValue"] {{
        color: {theme['text_primary']} !important;
        font-size: 2rem !important;
    }}
    
    [data-testid="stMetricLabel"] {{
        color: {theme['text_secondary']} !important;
    }}
    
    /* How to play section */
    .how-to-play {{
        background: rgba(255,255,255,0.05);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        border: 1px solid rgba(255,255,255,0.1);
    }}
    
    .how-to-play h3 {{
        color: #ffd700;
        margin-bottom: 15px;
    }}
    
    .how-to-play p {{
        color: {theme['text_secondary']};
        margin: 8px 0;
    }}
    
    /* Hint box styling */
    .hint-box {{
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        padding: 15px 25px;
        border-radius: 12px;
        text-align: center;
        font-size: 18px;
        font-weight: bold;
        margin: 10px 0;
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
    }}
    
    .hint-square {{
        background: #3b82f6 !important;
        animation: hint-pulse 1.5s infinite;
    }}
    
    @keyframes hint-pulse {{
        0% {{ box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.7); }}
        70% {{ box-shadow: 0 0 0 10px rgba(59, 130, 246, 0); }}
        100% {{ box-shadow: 0 0 0 0 rgba(59, 130, 246, 0); }}
    }}
</style>
""", unsafe_allow_html=True)

@dataclass
class Level:
    name: str
    board_size: int
    num_queens: int
    blocked_squares: List[Tuple[int, int]]
    description: str
    difficulty: str  # "Beginner", "Intermediate", or "Difficult"

def solve_n_queens(n, blocked=None):
    """Find one valid solution for N-Queens puzzle"""
    if blocked is None:
        blocked = set()
    else:
        blocked = set(blocked)
    
    def is_safe(board, row, col):
        if (row, col) in blocked:
            return False
        for i in range(row):
            if board[i] == col:
                return False
            if abs(board[i] - col) == abs(i - row):
                return False
        return True
    
    def solve(board, row):
        if row == n:
            return True
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                if solve(board, row + 1):
                    return True
                board[row] = -1
        return False
    
    board = [-1] * n
    if solve(board, 0):
        return [(i, board[i]) for i in range(n) if board[i] != -1]
    return []

def get_levels():
    """Generate 200 levels with 3 difficulty categories"""
    levels = []
    
    # ==================== BEGINNER LEVELS (1-70) - Yellow ====================
    # Simple boards, smaller sizes, fewer or no blocks
    
    # Levels 1-10: Very basic 4x4 and 5x5
    levels.append(Level("Level 1", 4, 4, [], "The Classic Start", "Beginner"))
    levels.append(Level("Level 2", 4, 4, [(1, 1)], "One Block", "Beginner"))
    levels.append(Level("Level 3", 4, 4, [(0, 0)], "Corner Block", "Beginner"))
    levels.append(Level("Level 4", 4, 4, [(2, 2)], "Center Block", "Beginner"))
    levels.append(Level("Level 5", 5, 5, [], "Growing Board", "Beginner"))
    levels.append(Level("Level 6", 5, 5, [(2, 2)], "5x5 Center", "Beginner"))
    levels.append(Level("Level 7", 5, 4, [(0, 0), (4, 4)], "Corner Blocks", "Beginner"))
    levels.append(Level("Level 8", 5, 5, [(1, 1)], "Inner Block", "Beginner"))
    levels.append(Level("Level 9", 5, 4, [(2, 2), (2, 3)], "Double Block", "Beginner"))
    levels.append(Level("Level 10", 5, 5, [(0, 2)], "Top Center", "Beginner"))
    
    # Levels 11-25: 5x5 and 6x6 with simple patterns
    levels.append(Level("Level 11", 6, 6, [], "Six Queens", "Beginner"))
    levels.append(Level("Level 12", 6, 5, [(2, 2), (3, 3)], "Diagonal Blocks", "Beginner"))
    levels.append(Level("Level 13", 6, 5, [(0, 2), (0, 3)], "Top Edge", "Beginner"))
    levels.append(Level("Level 14", 6, 6, [(1, 1)], "Single Inner", "Beginner"))
    levels.append(Level("Level 15", 6, 5, [(2, 2), (2, 3), (3, 2), (3, 3)], "Center Square", "Beginner"))
    levels.append(Level("Level 16", 6, 6, [(0, 0), (5, 5)], "Opposite Corners", "Beginner"))
    levels.append(Level("Level 17", 6, 5, [(0, 0), (0, 5)], "Top Corners", "Beginner"))
    levels.append(Level("Level 18", 6, 5, [(5, 0), (5, 5)], "Bottom Corners", "Beginner"))
    levels.append(Level("Level 19", 6, 6, [(3, 3)], "Mid Point", "Beginner"))
    levels.append(Level("Level 20", 6, 5, [(1, 1), (4, 4)], "Inner Diagonal", "Beginner"))
    levels.append(Level("Level 21", 6, 5, [(0, 3), (5, 2)], "Offset Points", "Beginner"))
    levels.append(Level("Level 22", 6, 6, [(2, 0), (2, 5)], "Row Ends", "Beginner"))
    levels.append(Level("Level 23", 6, 5, [(0, 0), (2, 2), (4, 4)], "Triple Diagonal", "Beginner"))
    levels.append(Level("Level 24", 6, 6, [(1, 3), (4, 2)], "Cross Points", "Beginner"))
    levels.append(Level("Level 25", 6, 5, [(3, 0), (3, 5)], "Middle Row Ends", "Beginner"))
    
    # Levels 26-40: 6x6 and 7x7 with moderate patterns
    levels.append(Level("Level 26", 7, 7, [], "Seven Queens", "Beginner"))
    levels.append(Level("Level 27", 7, 6, [(3, 3)], "Center Point", "Beginner"))
    levels.append(Level("Level 28", 7, 6, [(0, 0), (6, 6)], "Main Corners", "Beginner"))
    levels.append(Level("Level 29", 7, 6, [(0, 3), (6, 3)], "Vertical Center", "Beginner"))
    levels.append(Level("Level 30", 7, 6, [(3, 0), (3, 6)], "Horizontal Center", "Beginner"))
    levels.append(Level("Level 31", 7, 6, [(0, 0), (0, 6), (6, 0), (6, 6)], "All Corners", "Beginner"))
    levels.append(Level("Level 32", 7, 6, [(1, 1), (5, 5)], "Inner Corners", "Beginner"))
    levels.append(Level("Level 33", 7, 6, [(2, 2), (4, 4)], "Near Center", "Beginner"))
    levels.append(Level("Level 34", 7, 6, [(1, 3), (5, 3)], "Vertical Line", "Beginner"))
    levels.append(Level("Level 35", 7, 6, [(3, 1), (3, 5)], "Horizontal Line", "Beginner"))
    levels.append(Level("Level 36", 7, 5, [(2, 2), (2, 4), (4, 2), (4, 4)], "Square Pattern", "Beginner"))
    levels.append(Level("Level 37", 7, 6, [(0, 3), (3, 0), (3, 6), (6, 3)], "Plus Points", "Beginner"))
    levels.append(Level("Level 38", 7, 6, [(1, 1), (1, 5), (5, 1), (5, 5)], "Inner Square", "Beginner"))
    levels.append(Level("Level 39", 7, 6, [(0, 1), (0, 5)], "Top Row", "Beginner"))
    levels.append(Level("Level 40", 7, 6, [(6, 1), (6, 5)], "Bottom Row", "Beginner"))
    
    # Levels 41-55: 7x7 with more complex patterns
    levels.append(Level("Level 41", 7, 5, [(i, 3) for i in range(3)], "Top Column", "Beginner"))
    levels.append(Level("Level 42", 7, 5, [(i, 3) for i in range(4, 7)], "Bottom Column", "Beginner"))
    levels.append(Level("Level 43", 7, 5, [(3, i) for i in range(3)], "Left Row", "Beginner"))
    levels.append(Level("Level 44", 7, 5, [(3, i) for i in range(4, 7)], "Right Row", "Beginner"))
    levels.append(Level("Level 45", 7, 5, [(0, i) for i in range(3)], "Top Left Corner", "Beginner"))
    levels.append(Level("Level 46", 7, 5, [(0, i) for i in range(4, 7)], "Top Right Corner", "Beginner"))
    levels.append(Level("Level 47", 7, 5, [(6, i) for i in range(3)], "Bottom Left Corner", "Beginner"))
    levels.append(Level("Level 48", 7, 5, [(6, i) for i in range(4, 7)], "Bottom Right Corner", "Beginner"))
    levels.append(Level("Level 49", 7, 5, [(i, 0) for i in range(3)], "Left Top Edge", "Beginner"))
    levels.append(Level("Level 50", 7, 5, [(i, 6) for i in range(3)], "Right Top Edge", "Beginner"))
    levels.append(Level("Level 51", 8, 8, [], "Classic Eight", "Beginner"))
    levels.append(Level("Level 52", 8, 7, [(3, 3), (4, 4)], "Center Diagonal", "Beginner"))
    levels.append(Level("Level 53", 8, 7, [(0, 0), (7, 7)], "8x8 Corners", "Beginner"))
    levels.append(Level("Level 54", 8, 7, [(3, 3), (3, 4), (4, 3), (4, 4)], "8x8 Center", "Beginner"))
    levels.append(Level("Level 55", 8, 7, [(0, 3), (0, 4)], "Top Middle", "Beginner"))
    
    # Levels 56-70: 8x8 with easy patterns
    levels.append(Level("Level 56", 8, 7, [(7, 3), (7, 4)], "Bottom Middle", "Beginner"))
    levels.append(Level("Level 57", 8, 7, [(0, 0), (0, 7)], "Top Corners", "Beginner"))
    levels.append(Level("Level 58", 8, 7, [(7, 0), (7, 7)], "Bottom Corners", "Beginner"))
    levels.append(Level("Level 59", 8, 7, [(0, 0), (0, 7), (7, 0), (7, 7)], "8x8 All Corners", "Beginner"))
    levels.append(Level("Level 60", 8, 7, [(1, 1), (6, 6)], "Inner Diagonal", "Beginner"))
    levels.append(Level("Level 61", 8, 7, [(2, 2), (5, 5)], "Deep Inner", "Beginner"))
    levels.append(Level("Level 62", 8, 7, [(1, 1), (1, 6), (6, 1), (6, 6)], "Inner Frame Corners", "Beginner"))
    levels.append(Level("Level 63", 8, 7, [(2, 2), (2, 5), (5, 2), (5, 5)], "Center Frame", "Beginner"))
    levels.append(Level("Level 64", 8, 7, [(0, 4), (7, 3)], "Offset Vertical", "Beginner"))
    levels.append(Level("Level 65", 8, 7, [(4, 0), (3, 7)], "Offset Horizontal", "Beginner"))
    levels.append(Level("Level 66", 8, 6, [(i, 4) for i in range(4)], "Half Column", "Beginner"))
    levels.append(Level("Level 67", 8, 6, [(4, i) for i in range(4)], "Half Row", "Beginner"))
    levels.append(Level("Level 68", 8, 6, [(0, i) for i in range(4)], "Top Half Row", "Beginner"))
    levels.append(Level("Level 69", 8, 6, [(7, i) for i in range(4)], "Bottom Half Row", "Beginner"))
    levels.append(Level("Level 70", 8, 6, [(i, 0) for i in range(4)], "Left Half Column", "Beginner"))
    
    # ==================== INTERMEDIATE LEVELS (71-140) - Orange ====================
    # Medium difficulty, larger boards, more complex patterns
    
    # Levels 71-85: 8x8 with challenging patterns
    levels.append(Level("Level 71", 8, 6, [(i, i) for i in range(4)], "Diagonal Start", "Intermediate"))
    levels.append(Level("Level 72", 8, 6, [(i, 7-i) for i in range(4)], "Anti-Diagonal Start", "Intermediate"))
    levels.append(Level("Level 73", 8, 6, [(3, i) for i in range(8)], "Middle Row Blocked", "Intermediate"))
    levels.append(Level("Level 74", 8, 6, [(4, i) for i in range(8)], "Center Row Blocked", "Intermediate"))
    levels.append(Level("Level 75", 8, 6, [(i, 3) for i in range(8)], "Middle Col Blocked", "Intermediate"))
    levels.append(Level("Level 76", 8, 6, [(i, 4) for i in range(8)], "Center Col Blocked", "Intermediate"))
    levels.append(Level("Level 77", 8, 5, [(i, i) for i in range(8)], "Full Diagonal", "Intermediate"))
    levels.append(Level("Level 78", 8, 5, [(i, 7-i) for i in range(8)], "Full Anti-Diagonal", "Intermediate"))
    levels.append(Level("Level 79", 8, 6, [(0, i) for i in range(8)], "Top Row Blocked", "Intermediate"))
    levels.append(Level("Level 80", 8, 6, [(7, i) for i in range(8)], "Bottom Row Blocked", "Intermediate"))
    levels.append(Level("Level 81", 8, 6, [(i, 0) for i in range(8)], "Left Col Blocked", "Intermediate"))
    levels.append(Level("Level 82", 8, 6, [(i, 7) for i in range(8)], "Right Col Blocked", "Intermediate"))
    levels.append(Level("Level 83", 8, 5, [(3, i) for i in range(8)] + [(4, i) for i in range(8)], "Double Row", "Intermediate"))
    levels.append(Level("Level 84", 8, 5, [(i, 3) for i in range(8)] + [(i, 4) for i in range(8)], "Double Col", "Intermediate"))
    levels.append(Level("Level 85", 8, 6, [(2, 2), (2, 5), (5, 2), (5, 5)], "Diamond Points", "Intermediate"))
    
    # Levels 86-100: 9x9 boards
    levels.append(Level("Level 86", 9, 9, [], "Nine Queens", "Intermediate"))
    levels.append(Level("Level 87", 9, 8, [(4, 4)], "9x9 Center", "Intermediate"))
    levels.append(Level("Level 88", 9, 8, [(0, 0), (8, 8)], "9x9 Corners", "Intermediate"))
    levels.append(Level("Level 89", 9, 8, [(0, 0), (0, 8), (8, 0), (8, 8)], "9x9 All Corners", "Intermediate"))
    levels.append(Level("Level 90", 9, 7, [(4, i) for i in range(9)], "9x9 Center Row", "Intermediate"))
    levels.append(Level("Level 91", 9, 7, [(i, 4) for i in range(9)], "9x9 Center Col", "Intermediate"))
    levels.append(Level("Level 92", 9, 6, [(i, i) for i in range(9)], "9x9 Diagonal", "Intermediate"))
    levels.append(Level("Level 93", 9, 6, [(i, 8-i) for i in range(9)], "9x9 Anti-Diagonal", "Intermediate"))
    levels.append(Level("Level 94", 9, 7, [(0, i) for i in range(9)], "9x9 Top Row", "Intermediate"))
    levels.append(Level("Level 95", 9, 7, [(8, i) for i in range(9)], "9x9 Bottom Row", "Intermediate"))
    levels.append(Level("Level 96", 9, 7, [(i, 0) for i in range(9)], "9x9 Left Col", "Intermediate"))
    levels.append(Level("Level 97", 9, 7, [(i, 8) for i in range(9)], "9x9 Right Col", "Intermediate"))
    levels.append(Level("Level 98", 9, 7, [(1, 1), (1, 7), (7, 1), (7, 7)], "9x9 Inner Corners", "Intermediate"))
    levels.append(Level("Level 99", 9, 7, [(2, 2), (2, 6), (6, 2), (6, 6)], "9x9 Deep Corners", "Intermediate"))
    levels.append(Level("Level 100", 9, 6, [(3, 3), (3, 5), (5, 3), (5, 5), (4, 4)], "9x9 Center Plus", "Intermediate"))
    
    # Levels 101-115: 9x9 with complex patterns
    levels.append(Level("Level 101", 9, 6, [(i, j) for i in range(3, 6) for j in range(3, 6)], "9x9 Center Block", "Intermediate"))
    levels.append(Level("Level 102", 9, 7, [(0, 4), (4, 0), (4, 8), (8, 4)], "9x9 Cross Points", "Intermediate"))
    levels.append(Level("Level 103", 9, 6, [(0, i) for i in range(9)] + [(8, i) for i in range(9)], "9x9 Top Bottom", "Intermediate"))
    levels.append(Level("Level 104", 9, 6, [(i, 0) for i in range(9)] + [(i, 8) for i in range(9)], "9x9 Left Right", "Intermediate"))
    levels.append(Level("Level 105", 9, 6, [(2, i) for i in range(9)] + [(6, i) for i in range(9)], "9x9 Parallel Rows", "Intermediate"))
    levels.append(Level("Level 106", 9, 6, [(i, 2) for i in range(9)] + [(i, 6) for i in range(9)], "9x9 Parallel Cols", "Intermediate"))
    levels.append(Level("Level 107", 9, 6, [(i, i) for i in range(5)], "Half Diagonal", "Intermediate"))
    levels.append(Level("Level 108", 9, 6, [(i, 8-i) for i in range(5)], "Half Anti-Diag", "Intermediate"))
    levels.append(Level("Level 109", 9, 7, [(1, i) for i in range(1, 8)], "Inner Row", "Intermediate"))
    levels.append(Level("Level 110", 9, 7, [(7, i) for i in range(1, 8)], "Inner Bottom Row", "Intermediate"))
    levels.append(Level("Level 111", 9, 7, [(i, 1) for i in range(1, 8)], "Inner Col", "Intermediate"))
    levels.append(Level("Level 112", 9, 7, [(i, 7) for i in range(1, 8)], "Inner Right Col", "Intermediate"))
    levels.append(Level("Level 113", 10, 10, [], "Ten Queens", "Intermediate"))
    levels.append(Level("Level 114", 10, 9, [(4, 4), (4, 5), (5, 4), (5, 5)], "10x10 Center", "Intermediate"))
    levels.append(Level("Level 115", 10, 9, [(0, 0), (0, 9), (9, 0), (9, 9)], "10x10 Corners", "Intermediate"))
    
    # Levels 116-130: 10x10 boards
    levels.append(Level("Level 116", 10, 8, [(5, i) for i in range(10)], "10x10 Center Row", "Intermediate"))
    levels.append(Level("Level 117", 10, 8, [(i, 5) for i in range(10)], "10x10 Center Col", "Intermediate"))
    levels.append(Level("Level 118", 10, 7, [(i, i) for i in range(10)], "10x10 Diagonal", "Intermediate"))
    levels.append(Level("Level 119", 10, 7, [(i, 9-i) for i in range(10)], "10x10 Anti-Diag", "Intermediate"))
    levels.append(Level("Level 120", 10, 8, [(0, i) for i in range(10)], "10x10 Top Row", "Intermediate"))
    levels.append(Level("Level 121", 10, 8, [(9, i) for i in range(10)], "10x10 Bottom Row", "Intermediate"))
    levels.append(Level("Level 122", 10, 8, [(i, 0) for i in range(10)], "10x10 Left Col", "Intermediate"))
    levels.append(Level("Level 123", 10, 8, [(i, 9) for i in range(10)], "10x10 Right Col", "Intermediate"))
    levels.append(Level("Level 124", 10, 8, [(1, 1), (1, 8), (8, 1), (8, 8)], "10x10 Inner Corners", "Intermediate"))
    levels.append(Level("Level 125", 10, 7, [(2, 2), (2, 7), (7, 2), (7, 7)], "10x10 Deep Corners", "Intermediate"))
    levels.append(Level("Level 126", 10, 7, [(i, j) for i in range(3, 7) for j in range(3, 7)], "10x10 Center Block", "Intermediate"))
    levels.append(Level("Level 127", 10, 8, [(0, 5), (5, 0), (5, 9), (9, 5)], "10x10 Cross Points", "Intermediate"))
    levels.append(Level("Level 128", 10, 7, [(2, i) for i in range(10)] + [(7, i) for i in range(10)], "10x10 Parallel", "Intermediate"))
    levels.append(Level("Level 129", 10, 7, [(i, 2) for i in range(10)] + [(i, 7) for i in range(10)], "10x10 Vertical Parallel", "Intermediate"))
    levels.append(Level("Level 130", 10, 7, [(i, i) for i in range(5)] + [(i+5, 9-i) for i in range(5)], "Split Diagonals", "Intermediate"))
    
    # Levels 131-140: Mixed intermediate challenges
    levels.append(Level("Level 131", 10, 7, [(0, i) for i in range(5)] + [(9, i) for i in range(5, 10)], "Offset Rows", "Intermediate"))
    levels.append(Level("Level 132", 10, 7, [(i, 0) for i in range(5)] + [(i, 9) for i in range(5, 10)], "Offset Cols", "Intermediate"))
    levels.append(Level("Level 133", 10, 6, [(4, i) for i in range(10)] + [(5, i) for i in range(10)], "Double Center Row", "Intermediate"))
    levels.append(Level("Level 134", 10, 6, [(i, 4) for i in range(10)] + [(i, 5) for i in range(10)], "Double Center Col", "Intermediate"))
    levels.append(Level("Level 135", 11, 11, [], "Eleven Queens", "Intermediate"))
    levels.append(Level("Level 136", 11, 10, [(5, 5)], "11x11 Center Point", "Intermediate"))
    levels.append(Level("Level 137", 11, 10, [(0, 0), (0, 10), (10, 0), (10, 10)], "11x11 Corners", "Intermediate"))
    levels.append(Level("Level 138", 11, 9, [(5, i) for i in range(11)], "11x11 Center Row", "Intermediate"))
    levels.append(Level("Level 139", 11, 9, [(i, 5) for i in range(11)], "11x11 Center Col", "Intermediate"))
    levels.append(Level("Level 140", 11, 8, [(i, i) for i in range(11)], "11x11 Diagonal", "Intermediate"))
    
    # ==================== DIFFICULT LEVELS (141-200) - Red ====================
    # Hard puzzles, large boards, complex blocking patterns
    
    # Levels 141-155: 11x11 challenging patterns
    levels.append(Level("Level 141", 11, 8, [(i, 10-i) for i in range(11)], "11x11 Anti-Diag", "Difficult"))
    levels.append(Level("Level 142", 11, 7, [(i, i) for i in range(11)] + [(i, 10-i) for i in range(11)], "11x11 X Pattern", "Difficult"))
    levels.append(Level("Level 143", 11, 8, [(0, i) for i in range(11)] + [(10, i) for i in range(11)], "11x11 Top Bottom", "Difficult"))
    levels.append(Level("Level 144", 11, 8, [(i, 0) for i in range(11)] + [(i, 10) for i in range(11)], "11x11 Left Right", "Difficult"))
    levels.append(Level("Level 145", 11, 7, [(i, j) for i in range(4, 7) for j in range(4, 7)], "11x11 Center Block", "Difficult"))
    levels.append(Level("Level 146", 11, 8, [(0, 5), (5, 0), (5, 10), (10, 5), (5, 5)], "11x11 Star", "Difficult"))
    levels.append(Level("Level 147", 11, 7, [(2, i) for i in range(11)] + [(8, i) for i in range(11)], "11x11 Parallel Rows", "Difficult"))
    levels.append(Level("Level 148", 11, 7, [(i, 2) for i in range(11)] + [(i, 8) for i in range(11)], "11x11 Parallel Cols", "Difficult"))
    levels.append(Level("Level 149", 11, 7, [(i, j) for i in [0, 10] for j in range(11)] + [(i, j) for i in range(11) for j in [0, 10]], "11x11 Frame", "Difficult"))
    levels.append(Level("Level 150", 11, 8, [(i, i) for i in range(6)], "Half Main Diag", "Difficult"))
    levels.append(Level("Level 151", 12, 12, [], "Twelve Queens", "Difficult"))
    levels.append(Level("Level 152", 12, 11, [(5, 5), (5, 6), (6, 5), (6, 6)], "12x12 Center", "Difficult"))
    levels.append(Level("Level 153", 12, 11, [(0, 0), (0, 11), (11, 0), (11, 11)], "12x12 Corners", "Difficult"))
    levels.append(Level("Level 154", 12, 10, [(6, i) for i in range(12)], "12x12 Center Row", "Difficult"))
    levels.append(Level("Level 155", 12, 10, [(i, 6) for i in range(12)], "12x12 Center Col", "Difficult"))
    
    # Levels 156-170: 12x12 extreme patterns
    levels.append(Level("Level 156", 12, 9, [(i, i) for i in range(12)], "12x12 Full Diagonal", "Difficult"))
    levels.append(Level("Level 157", 12, 9, [(i, 11-i) for i in range(12)], "12x12 Anti-Diagonal", "Difficult"))
    levels.append(Level("Level 158", 12, 8, [(i, i) for i in range(12)] + [(i, 11-i) for i in range(12)], "12x12 X Pattern", "Difficult"))
    levels.append(Level("Level 159", 12, 9, [(0, i) for i in range(12)] + [(11, i) for i in range(12)], "12x12 Top Bottom", "Difficult"))
    levels.append(Level("Level 160", 12, 9, [(i, 0) for i in range(12)] + [(i, 11) for i in range(12)], "12x12 Left Right", "Difficult"))
    levels.append(Level("Level 161", 12, 8, [(i, j) for i in range(4, 8) for j in range(4, 8)], "12x12 Center Block", "Difficult"))
    levels.append(Level("Level 162", 12, 9, [(3, i) for i in range(12)] + [(8, i) for i in range(12)], "12x12 Parallel Rows", "Difficult"))
    levels.append(Level("Level 163", 12, 9, [(i, 3) for i in range(12)] + [(i, 8) for i in range(12)], "12x12 Parallel Cols", "Difficult"))
    levels.append(Level("Level 164", 12, 8, [(5, i) for i in range(12)] + [(6, i) for i in range(12)], "12x12 Double Row", "Difficult"))
    levels.append(Level("Level 165", 12, 8, [(i, 5) for i in range(12)] + [(i, 6) for i in range(12)], "12x12 Double Col", "Difficult"))
    levels.append(Level("Level 166", 12, 8, [(i, j) for i in [0, 11] for j in range(12)] + [(i, j) for i in range(12) for j in [0, 11]], "12x12 Frame", "Difficult"))
    levels.append(Level("Level 167", 12, 9, [(i, i) for i in range(6)] + [(i+6, 5-i+6) for i in range(6)], "Split X Pattern", "Difficult"))
    levels.append(Level("Level 168", 12, 9, [(2, i) for i in range(12)] + [(9, i) for i in range(12)], "Wide Parallel", "Difficult"))
    levels.append(Level("Level 169", 12, 9, [(i, 2) for i in range(12)] + [(i, 9) for i in range(12)], "Wide Vertical", "Difficult"))
    levels.append(Level("Level 170", 12, 8, [(i, j) for i in range(3, 9) for j in range(3, 9)], "Large Center Block", "Difficult"))
    
    # Levels 171-185: 13x13 and beyond
    levels.append(Level("Level 171", 13, 13, [], "Thirteen Queens", "Difficult"))
    levels.append(Level("Level 172", 13, 12, [(6, 6)], "13x13 Center Point", "Difficult"))
    levels.append(Level("Level 173", 13, 12, [(0, 0), (0, 12), (12, 0), (12, 12)], "13x13 Corners", "Difficult"))
    levels.append(Level("Level 174", 13, 11, [(6, i) for i in range(13)], "13x13 Center Row", "Difficult"))
    levels.append(Level("Level 175", 13, 11, [(i, 6) for i in range(13)], "13x13 Center Col", "Difficult"))
    levels.append(Level("Level 176", 13, 10, [(i, i) for i in range(13)], "13x13 Diagonal", "Difficult"))
    levels.append(Level("Level 177", 13, 10, [(i, 12-i) for i in range(13)], "13x13 Anti-Diag", "Difficult"))
    levels.append(Level("Level 178", 13, 9, [(i, i) for i in range(13)] + [(i, 12-i) for i in range(13)], "13x13 X Pattern", "Difficult"))
    levels.append(Level("Level 179", 13, 10, [(i, j) for i in range(5, 8) for j in range(5, 8)], "13x13 Center Block", "Difficult"))
    levels.append(Level("Level 180", 13, 10, [(3, i) for i in range(13)] + [(9, i) for i in range(13)], "13x13 Parallel", "Difficult"))
    levels.append(Level("Level 181", 14, 14, [], "Fourteen Queens", "Difficult"))
    levels.append(Level("Level 182", 14, 13, [(6, 6), (6, 7), (7, 6), (7, 7)], "14x14 Center", "Difficult"))
    levels.append(Level("Level 183", 14, 12, [(7, i) for i in range(14)], "14x14 Center Row", "Difficult"))
    levels.append(Level("Level 184", 14, 12, [(i, 7) for i in range(14)], "14x14 Center Col", "Difficult"))
    levels.append(Level("Level 185", 14, 11, [(i, i) for i in range(14)], "14x14 Diagonal", "Difficult"))
    
    # Levels 186-200: Ultimate challenges
    levels.append(Level("Level 186", 14, 10, [(i, i) for i in range(14)] + [(i, 13-i) for i in range(14)], "14x14 X Pattern", "Difficult"))
    levels.append(Level("Level 187", 14, 11, [(i, j) for i in range(5, 9) for j in range(5, 9)], "14x14 Center Block", "Difficult"))
    levels.append(Level("Level 188", 14, 11, [(4, i) for i in range(14)] + [(9, i) for i in range(14)], "14x14 Parallel", "Difficult"))
    levels.append(Level("Level 189", 15, 15, [], "Fifteen Queens", "Difficult"))
    levels.append(Level("Level 190", 15, 14, [(7, 7)], "15x15 Center Point", "Difficult"))
    levels.append(Level("Level 191", 15, 13, [(7, i) for i in range(15)], "15x15 Center Row", "Difficult"))
    levels.append(Level("Level 192", 15, 13, [(i, 7) for i in range(15)], "15x15 Center Col", "Difficult"))
    levels.append(Level("Level 193", 15, 12, [(i, i) for i in range(15)], "15x15 Diagonal", "Difficult"))
    levels.append(Level("Level 194", 15, 11, [(i, i) for i in range(15)] + [(i, 14-i) for i in range(15)], "15x15 X Pattern", "Difficult"))
    levels.append(Level("Level 195", 15, 12, [(i, j) for i in range(6, 9) for j in range(6, 9)], "15x15 Center Block", "Difficult"))
    levels.append(Level("Level 196", 16, 16, [], "Sixteen Queens", "Difficult"))
    levels.append(Level("Level 197", 16, 14, [(8, i) for i in range(16)], "16x16 Center Row", "Difficult"))
    levels.append(Level("Level 198", 16, 13, [(i, i) for i in range(16)], "16x16 Diagonal", "Difficult"))
    levels.append(Level("Level 199", 16, 12, [(i, i) for i in range(16)] + [(i, 15-i) for i in range(16)], "16x16 X Pattern", "Difficult"))
    levels.append(Level("Level 200", 16, 12, [(i, j) for i in range(6, 10) for j in range(6, 10)], "Ultimate Challenge", "Difficult"))
    
    return levels

levels = get_levels()

# Session state defaults
defaults = {
    "current_level": 0,
    "game_started": False,
    "queens": set(),
    "correct": set(),
    "wrong": set(),
    "strikes": 0,
    "completed": set(),
    "failed": False,
    "theme": "dark"
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def reset_level(level_index=None):
    if level_index is not None:
        st.session_state.current_level = level_index
    st.session_state.queens = set()
    st.session_state.correct = set()
    st.session_state.wrong = set()
    st.session_state.strikes = 0
    st.session_state.failed = False
    st.session_state.game_started = True

def has_conflict(queens, row, col):
    for r, c in queens:
        if r == row or c == col or abs(r - row) == abs(c - col):
            return True
    return False

def render_board(level):
    theme = get_theme_styles()
    size = level.board_size
    blocked = set(level.blocked_squares)
    
    # Calculate cell size based on board size
    cell_size = max(45, 70 - size * 3)
    
    st.markdown(f"""
    <style>
        .board-wrapper {{
            display: flex;
            justify-content: center;
            padding: 20px;
        }}
    </style>
    """, unsafe_allow_html=True)
    
    for r in range(size):
        cols = st.columns([1] * size)
        for c in range(size):
            is_blocked = (r, c) in blocked
            is_correct = (r, c) in st.session_state.correct
            is_wrong = (r, c) in st.session_state.wrong
            is_light = (r + c) % 2 == 0
            
            if is_blocked:
                color = theme['blocked_color']
                label = "🚫"
                text_color = "#666"
            elif is_correct:
                color = theme['correct_color']
                label = "♛"
                text_color = "#ffffff"
            elif is_wrong:
                color = theme['wrong_color']
                label = "✖"
                text_color = "#ffffff"
            else:
                color = theme['board_light'] if is_light else theme['board_dark']
                label = ""
                text_color = "#333" if is_light else "#fff"
            
            with cols[c]:
                st.markdown(f"""
                <style>
                    [data-testid="stButton"] > button[kind="secondary"]:nth-of-type(1) {{
                        height: {cell_size}px !important;
                        min-height: {cell_size}px !important;
                    }}
                    div[data-testid="stVerticalBlock"] div[data-testid="stButton"]:has(button[key="btn_{r}_{c}"]) button {{
                        background: {color} !important;
                        color: {text_color} !important;
                        height: {cell_size}px !important;
                        min-height: {cell_size}px !important;
                        font-size: {cell_size // 2}px !important;
                        border: 2px solid rgba(0,0,0,0.2) !important;
                        box-shadow: inset 0 -3px 0 rgba(0,0,0,0.15) !important;
                        border-radius: 6px !important;
                    }}
                    div[data-testid="stVerticalBlock"] div[data-testid="stButton"]:has(button[key="btn_{r}_{c}"]) button:hover {{
                        filter: brightness(1.1) !important;
                        transform: scale(1.02) !important;
                    }}
                </style>
                """, unsafe_allow_html=True)
                
                disabled = is_blocked or st.session_state.failed or (r, c) in st.session_state.wrong
                if st.button(label, key=f"btn_{r}_{c}", use_container_width=True, disabled=disabled):
                    if is_correct:
                        st.session_state.correct.remove((r, c))
                        st.session_state.queens.remove((r, c))
                    elif not is_wrong:
                        if has_conflict(st.session_state.queens, r, c):
                            st.session_state.wrong.add((r, c))
                            st.session_state.strikes += 1
                            if st.session_state.strikes >= 3:
                                st.session_state.failed = True
                        else:
                            st.session_state.correct.add((r, c))
                            st.session_state.queens.add((r, c))
                    st.rerun()

def level_complete(level):
    return len(st.session_state.correct) == level.num_queens

def get_difficulty_color(difficulty):
    colors = {
        "Beginner": "#22c55e",
        "Easy": "#3b82f6",
        "Medium": "#f59e0b",
        "Hard": "#ef4444",
        "Expert": "#8b5cf6",
        "Master": "#ec4899"
    }
    return colors.get(difficulty, "#6b7280")

# Theme toggle in sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    theme_choice = st.radio(
        "🎨 Theme",
        ["🌙 Dark Mode", "☀️ Light Mode"],
        index=0 if st.session_state.theme == "dark" else 1
    )
    if "Dark" in theme_choice and st.session_state.theme != "dark":
        st.session_state.theme = "dark"
        st.rerun()
    elif "Light" in theme_choice and st.session_state.theme != "light":
        st.session_state.theme = "light"
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 📊 Progress")
    completed_count = len(st.session_state.completed)
    st.progress(completed_count / 100)
    st.markdown(f"**{completed_count}/100** levels completed")
    
    st.markdown("---")
    st.markdown("### 📖 How to Play")
    st.markdown("""
    - Click squares to place queens ♛
    - Queens can't attack each other
    - **Green** = Correct placement ✅
    - **Red** = Wrong placement ❌
    - 3 strikes and you're out! 💀
    """)

# Main content
if not st.session_state.game_started:
    st.markdown('<div class="main-title">♛ N-Queens Ultimate ♛</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">100 Challenging Levels • 3 Strikes System • Can You Master Them All?</div>', unsafe_allow_html=True)
    
    # Progress overview
    completed_count = len(st.session_state.completed)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🏆 Completed", f"{completed_count}/100")
    with col2:
        st.metric("⭐ Progress", f"{completed_count}%")
    with col3:
        beginner_done = len([i for i in st.session_state.completed if i < 10])
        st.metric("🌱 Beginner", f"{beginner_done}/10")
    with col4:
        master_done = len([i for i in st.session_state.completed if i >= 85])
        st.metric("👑 Master", f"{master_done}/15")
    
    st.markdown("---")
    
    # Level filter
    difficulty_filter = st.selectbox(
        "Filter by Difficulty",
        ["All Levels", "Beginner", "Easy", "Medium", "Hard", "Expert", "Master"]
    )
    
    # Display levels in grid
    filtered_levels = [(i, l) for i, l in enumerate(levels) 
                       if difficulty_filter == "All Levels" or l.difficulty == difficulty_filter]
    
    for row_start in range(0, len(filtered_levels), 5):
        cols = st.columns(5)
        for j in range(5):
            idx_in_filtered = row_start + j
            if idx_in_filtered >= len(filtered_levels):
                continue
            
            actual_idx, level = filtered_levels[idx_in_filtered]
            done = actual_idx in st.session_state.completed
            diff_color = get_difficulty_color(level.difficulty)
            
            with cols[j]:
                card_bg = "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)" if done else f"linear-gradient(135deg, {diff_color} 0%, {diff_color}dd 100%)"
                st.markdown(f"""
                <div style="
                    background: {card_bg};
                    border-radius: 15px;
                    padding: 15px;
                    color: white;
                    text-align: center;
                    margin-bottom: 10px;
                    min-height: 140px;
                    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
                    border: 2px solid rgba(255,255,255,0.15);
                ">
                    <h4 style="margin: 0 0 8px 0;">{"✅" if done else "🎯"} {level.name}</h4>
                    <p style="margin: 5px 0; font-size: 0.85em; opacity: 0.9;">{level.description}</p>
                    <p style="margin: 5px 0; font-size: 0.8em;">{level.board_size}×{level.board_size} • {level.num_queens} Queens</p>
                    <span style="
                        background: rgba(0,0,0,0.2);
                        padding: 3px 10px;
                        border-radius: 10px;
                        font-size: 0.75em;
                    ">{level.difficulty}</span>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("▶️ Play", key=f"play_{actual_idx}", use_container_width=True):
                    reset_level(actual_idx)
                    st.rerun()

else:
    # Game screen
    level = levels[st.session_state.current_level]
    diff_color = get_difficulty_color(level.difficulty)
    
    st.markdown(f'<div class="main-title">♛ {level.name} ♛</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="subtitle">{level.description} • <span style="color: {diff_color}; font-weight: bold;">{level.difficulty}</span></div>', unsafe_allow_html=True)
    
    # Stats row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("👑 Queens", f"{len(st.session_state.correct)}/{level.num_queens}")
    with col2:
        st.metric("📐 Board", f"{level.board_size}×{level.board_size}")
    with col3:
        st.metric("📊 Level", f"{st.session_state.current_level + 1}/100")
    with col4:
        remaining = 3 - st.session_state.strikes
        hearts = "❤️" * remaining + "🖤" * st.session_state.strikes
        st.metric("💔 Lives", hearts)
    
    # Strike warning box
    if st.session_state.strikes > 0:
        strike_text = f"⚠️ STRIKES: {st.session_state.strikes}/3 — {3 - st.session_state.strikes} {'lives' if 3 - st.session_state.strikes > 1 else 'life'} remaining!"
        st.markdown(f'<div class="strike-box">{strike_text}</div>', unsafe_allow_html=True)
    
    # Control buttons
    btn_col1, btn_col2, btn_col3, btn_col4 = st.columns(4)
    with btn_col1:
        if st.button("🏠 Menu", use_container_width=True):
            st.session_state.game_started = False
            st.rerun()
    with btn_col2:
        if st.button("🔄 Reset", use_container_width=True):
            reset_level(st.session_state.current_level)
            st.rerun()
    with btn_col3:
        if st.session_state.current_level > 0:
            if st.button("⬅️ Previous", use_container_width=True):
                reset_level(st.session_state.current_level - 1)
                st.rerun()
    with btn_col4:
        if st.session_state.current_level < len(levels) - 1:
            if st.button("➡️ Next", use_container_width=True):
                reset_level(st.session_state.current_level + 1)
                st.rerun()
    
    st.markdown("---")
    
    # Render the board
    render_board(level)
    
    # Check win/lose conditions
    if st.session_state.failed:
        st.markdown('<div class="fail-box">💀 GAME OVER! 3 Strikes — Level Failed!</div>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Try Again", use_container_width=True, type="primary"):
                reset_level(st.session_state.current_level)
                st.rerun()
        with col2:
            if st.button("🏠 Back to Menu", use_container_width=True):
                st.session_state.game_started = False
                st.rerun()
    elif level_complete(level):
        st.session_state.completed.add(st.session_state.current_level)
        st.balloons()
        st.markdown('<div class="success-box">🎉 LEVEL COMPLETE! 🎉</div>', unsafe_allow_html=True)
        
        if st.session_state.current_level < len(levels) - 1:
            col1, col2 = st.columns(2)
            with col1:
                if st.button("▶️ Next Level", use_container_width=True, type="primary"):
                    reset_level(st.session_state.current_level + 1)
                    st.rerun()
            with col2:
                if st.button("🏠 Back to Menu", use_container_width=True):
                    st.session_state.game_started = False
                    st.rerun()
        else:
            st.markdown("### 🏆 Congratulations! You've completed all 100 levels!")
            if st.button("🏠 Back to Menu", use_container_width=True):
                st.session_state.game_started = False
                st.rerun()

# Footer
st.markdown("---")
st.markdown(f"""
<p style="text-align: center; color: {'#6b7280' if st.session_state.theme == 'dark' else '#9ca3af'}; font-size: 0.9em;">
    ♛ N-Queens Ultimate • {len(st.session_state.completed)}/100 Levels Completed • Made with ❤️
</p>
""", unsafe_allow_html=True)
