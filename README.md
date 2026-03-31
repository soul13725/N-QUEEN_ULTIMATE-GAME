♛ N-Queens Ultimate
A modern Streamlit-based puzzle game inspired by the classic N-Queens problem.
Place queens on the board so that no two queens attack each other. Progress through 100 increasingly
difficult handcrafted levels, each with unique blocked-square patterns, a 3-strike system, difficulty
categories, hints, and a polished animated UI.

✨ Features
100 handcrafted levels
3 difficulty categories:
🟡 Beginner
🟠 Intermediate
🔴 Difficult
3-strike system
Light and Dark mode support
Animated, colorful UI
Green squares for correct queen placements
Red squares for wrong placements
Blocked cells and custom level patterns
Progress tracking
Responsive board sizing
Sidebar controls and level filters
🎮 How to Play
Select a level from the menu.
Click a square to place a queen ♛.
Queens cannot attack each other:
Same row
Same column
Same diagonal
Correct placements turn green.
Wrong placements turn red and give you a strike.
You lose the level after 3 strikes.
Place all required queens to complete the level.

🧠 Difficulty System
Difficulty Color Description
Beginner Yellow Smaller boards and simpler patterns
Intermediate Orange Medium-size boards with more obstacles
Difficult Red Large boards and complex blocking layouts

📦 Installation
Clone the repository:
git clone https://github.com/soul13725/N-QUEEN_ULTIMATE-GAME
cd n-queens-ultimate
Install dependencies:
pip install streamlit
▶️ Running the Game
Save the main code as:
app.py
Then run:
streamlit run app.py
After launching, Streamlit will open the game in your browser.

📁 Project Structure
n-queens-ultimate/
│
├── app.py          # Main Streamlit application
├── README.md       # Project documentation
└── assets/         # Optional screenshots or icons

⚙️ Built With
Python
Streamlit
HTML/CSS Styling
Session State for game progression
🚀 Future Improvements
Possible future additions:
Sound effects and music
Timer / speedrun mode
Leaderboard system
Save progress permanently
Daily challenge levels
Hint system using an N-Queens solver
Mobile-friendly layout
Multiplayer challenge mode

📜 License
This project is open source and available under the MIT License.
👤 Author
Created by Soul
If you enjoyed the project, consider starring the repository ⭐
