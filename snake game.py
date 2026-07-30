<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Snake Hunter</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header>
        <h1>🐍 Snake Hunter</h1>
        <p>Eat food, grow longer, and eat smaller snakes!</p>
    </header>

    <div class="game-container">

        <div class="score-board">
            <div>Score: <span id="score">0</span></div>
            <div>Length: <span id="length">1</span></div>
            <button id="restartBtn">Restart</button>
        </div>

        <canvas id="gameCanvas" width="600" height="600"></canvas>

        <div class="instructions">
            <h2>How to Play</h2>
            <ul>
                <li>⬆️⬇️⬅️➡️ Move with Arrow Keys</li>
                <li>🍎 Eat food to grow</li>
                <li>🐍 Eat snakes smaller than you</li>
                <li>❌ Avoid larger snakes</li>
                <li>🏆 Become the biggest snake!</li>
            </ul>
        </div>

    </div>

    <script src="script.js"></script>

</body>
</html>