<h1>Tic Tac Toe AI - Using Python</h1>

<p>An intelligent Tic Tac Toe game built with Pygame featuring an unbeatable AI opponent powered by the Minimax algorithm with alpha-beta pruning. Play on 3x3, 4x4, or 5x5 boards with a modern, polished user interface.</p>

<p>
<img src="https://img.shields.io/badge/python-3.7+-blue.svg">
<img src="https://img.shields.io/badge/pygame-2.0+-green.svg">
<img src="https://img.shields.io/badge/license-MIT-green.svg">
</p>

<h2>📋 Table of Contents</h2>
<ul>
<li><a href="#overview">Overview</a></li>
<li><a href="#features">Features</a></li>
<li><a href="#screenshots">Screenshots</a></li>
<li><a href="#installation">Installation</a></li>
<li><a href="#how-to-play">How to Play</a></li>
<li><a href="#ai-implementation">AI Implementation</a></li>
<li><a href="#game-modes">Game Modes</a></li>
<li><a href="#controls">Controls</a></li>
<li><a href="#customization">Customization</a></li>
<li><a href="#technical-details">Technical Details</a></li>
<li><a href="#project-structure">Project Structure</a></li>
<li><a href="#future-enhancements">Future Enhancements</a></li>
<li><a href="#contributing">Contributing</a></li>
<li><a href="#license">License</a></li>
</ul>

<h2 id="overview">🎯 Overview</h2>
<p>This is a feature-rich Tic Tac Toe game that goes beyond the classic 3x3 board. Challenge yourself against an AI opponent that uses the Minimax algorithm to make optimal moves. The game features a modern, clean UI with smooth animations and multiple board sizes.</p>

<h3>Why This Game Stands Out</h3>
<ul>
<li><strong>Intelligent AI</strong>: Uses Minimax algorithm with alpha-beta pruning for optimal play</li>
<li><strong>Multiple Board Sizes</strong>: 3x3, 4x4, 5x5</li>
<li><strong>Modern UI</strong>: Clean design, animations, hover effects</li>
<li><strong>Adjustable Difficulty</strong></li>
<li><strong>Visual Feedback</strong> with animations</li>
<li><strong>Optimized Performance</strong></li>
</ul>

<h2 id="features">✨ Features</h2>

<h3>Core Features</h3>
<ul>
<li>Unbeatable AI</li>
<li>3x3, 4x4, 5x5 game boards</li>
<li>Choose X or O</li>
<li>Modern UI, animations, hover effects</li>
<li>Game status display, win/draw detection</li>
</ul>

<h3>Advanced Features</h3>
<ul>
<li>Alpha-beta pruning</li>
<li>Depth limiting for larger boards</li>
<li>Heuristic evaluation function</li>
<li>Intelligent center-first move</li>
<li>Hover previews</li>
<li>Advanced restart options</li>
</ul>

<h2 id="screenshots">📸 Screenshots</h2>
<p>Add screenshots here.</p>

<h2 id="installation">📥 Installation</h2>

<h3>Step 1: Clone Repo</h3>
<pre><code>git clone https://github.com/yourusername/tictactoe-ai-game.git
cd tictactoe-ai-game
</code></pre>

<h3>Step 2: Install Dependencies</h3>
<pre><code>pip install -r requirements.txt
</code></pre>

<h3>Step 3: Run the Game</h3>
<pre><code>python tictactoe_ai.py
</code></pre>

<h2 id="how-to-play">🎮 How to Play</h2>
<ol>
<li>Choose your side (X or O)</li>
<li>Select board size</li>
<li>Click a square to play</li>
<li>AI automatically responds</li>
<li>Get 3/4/5 in a row to win</li>
</ol>

<h2 id="ai-implementation">🤖 AI Implementation</h2>

<h3>Minimax Algorithm</h3>
<p>Evaluates all possible outcomes and chooses optimal moves.</p>

<h3>Alpha-Beta Pruning</h3>
<p>Speeds up minimax by ignoring irrelevant branches.</p>

<h3>Depth Limiting</h3>
<ul>
<li>3x3 → full depth</li>
<li>4x4 → depth 3</li>
<li>5x5 → depth 2</li>
</ul>

<h3>Heuristic Evaluation</h3>
<p>Scores board by counting potential winning lines.</p>

<h3>AI Difficulty</h3>
<pre><code>AI_DIFFICULTY = 0.75
</code></pre>

<h2 id="game-modes">🎲 Game Modes</h2>
<h3>3x3 Classic</h3>
<p>Unbeatable AI, fast games.</p>

<h3>4x4 Intermediate</h3>
<p>Strong but beatable.</p>

<h3>5x5 Expert</h3>
<p>Complex gameplay, depth-limited AI.</p>

<h2 id="controls">🎛️ Controls</h2>
<ul>
<li><strong>Left Click</strong>: Select moves and buttons</li>
<li>Hover: shows preview</li>
</ul>

<h2 id="customization">🎨 Customization</h2>

<h3>AI Difficulty</h3>
<pre><code>AI_DIFFICULTY = 0.75
</code></pre>

<h3>Board Depth Limits</h3>
<pre><code># in set_board_size()
MAX_DEPTH = 3
</code></pre>

<h3>Color Scheme</h3>
<pre><code>MAIN_BG = (135, 142, 136)
LINE_COLOR = (37, 141, 132)
CROSS_COLOR = (45, 45, 45)
</code></pre>

<h3>Window Size</h3>
<pre><code>WIDTH, HEIGHT = 600, 750
</code></pre>

<h3>Animation Speed</h3>
<pre><code>pygame.time.wait(400)
</code></pre>

<h2 id="technical-details">🔧 Technical Details</h2>

<h3>Architecture</h3>
<pre><code>Main Loop
 ├── Event Handling
 ├── State Management
 ├── Game Logic
 ├── AI (Minimax)
 └── Rendering
</code></pre>

<h3>Performance</h3>
<ul>
<li>3x3 → ~5478 states</li>
<li>4x4 → ~4000 states</li>
<li>5x5 → 625 states</li>
</ul>

<h2 id="project-structure">📁 Project Structure</h2>

<pre><code>tictactoe-ai-game/
├── tictactoe_ai.py
├── requirements.txt
├── README.md
├── LICENSE
├── screenshots/
├── assets/
└── docs/
</code></pre>

<h2 id="future-enhancements">🚀 Future Enhancements</h2>
<ul>
<li>Sound effects</li>
<li>Multiplayer mode</li>
<li>Online mode</li>
<li>Undo feature</li>
<li>Statistics</li>
<li>Themes</li>
<li>Tutorial mode</li>
<li>AI vs AI</li>
<li>Mobile version</li>
</ul>

<h2 id="contributing">🤝 Contributing</h2>
<p>Contributions welcome!</p>

<ol>
<li>Fork repo</li>
<li>Create feature branch</li>
<li>Submit pull request</li>
</ol>

<h2 id="license">📝 License</h2>
<p>MIT License</p>

<h2>👨‍💻 Author</h2>
<p>Your Name<br>
GitHub: <a href="#">@yourusername</a></p>

<h2>🙏 Acknowledgments</h2>
<ul>
<li>Pygame Community</li>
<li>Minimax Algorithm</li>
<li>Alpha-Beta Pruning</li>
</ul>

<h2>📚 Learning Resources</h2>
<ul>
<li>Pygame documentation</li>
<li>Minimax tutorials</li>
</ul>

<hr>
<p><strong>⭐ If you found this project helpful, please give it a star!</strong></p>
<p><strong>Made with ❤️ and ☕ by Your Name</strong></p>
