# Chess Coach

A personal chess coach that runs in the browser. It loads your last two months of games from the Chess.com public API, rates every move with Stockfish running on your device, and builds a 15-minute daily training plan from the mistakes that keep costing you games.

Live at https://yazan-chess-coach.netlify.app

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole app: CSS, markup, the pure logic between `/* CORE-START */` and `/* CORE-END */`, then the app block (engine, board, rendering). |
| `engine/stockfish-19-lite-single.js`, `.wasm` | Stockfish 19 Lite, single-threaded WASM build from the `stockfish` npm package (v19.0.1). Needs no special headers. iOS 16 or newer. |
| `engine/Copying.txt` | Stockfish's GPLv3 licence. Source: https://github.com/nmrugg/stockfish.js |
| `vendor/chess.min.js` | chess.js 0.10.3 (BSD-2-Clause, see `vendor/chess.js-LICENSE.txt`). |
| `puzzles/puzzles.json` | 2,814 puzzles from the [Lichess puzzle database](https://database.lichess.org/#puzzles) (CC0), rated 400–1900, up to 16 per theme per 100-point band, only well-tested ones (popularity ≥ 85, ≥ 300 plays). |
| `netlify.toml` | No build step; cache headers for the engine and the page. |

If Stockfish 19 doesn't start (for example on iOS 15 or older), the app falls back to Stockfish 10 from cdnjs.

## Moving pieces

Drag a piece, or tap it and then tap a square. In Review that starts your own line from the current position, and each move in it is rated the same way as game moves. In Coach it checks your answer to a position where you went wrong. Pawns always promote to a queen.

## Explain

Every rated move in Review, every "Fix a mistake" position and every opening drill has an Explain button. The explanation is built on the device from Stockfish's best lines, not from an AI model: forced mates given or missed, pieces left undefended or attacked more times than defended, forks, checks that win material, threats left unanswered, and material you could have won. Each explanation can play its line on the board.

## Train

- **Puzzles**: picked at your puzzle rating (starts at 1000, Elo-style updates) from your weakest theme, or a theme you choose. Every try is saved with the moves you played. Missed puzzles come back after 12 hours, then 1, 3, 7 and 21 days.
- **Openings**: your games grouped by opening and colour. For each opening the app finds the first inaccuracy or worse in your first 12 moves, replays your own line up to that point, and asks for the better move. Same review schedule as puzzles.
- **Today's plan**: Start buttons in Coach open a timed puzzle session in the app and tick the block off when the time is up.

Practice history is stored in the browser (localStorage): `cc4.hist`, `cc4.pz`, `cc4.op`.

## Deploy

```sh
netlify deploy --prod --dir . --site 15f54cdf-18d0-4974-bb65-87c44732bd72
```

## Testing the core logic

Everything between the `CORE` markers and between the `TRAIN` markers is pure JavaScript with no DOM access, so it can be pulled out and run in Node with chess.js.

## Credits

Pieces: cburnett set from Lichess (CC BY-SA 3.0). Puzzles: Lichess puzzle database (CC0). Engine: Stockfish (GPLv3) via stockfish.js. Not affiliated with Chess.com or Lichess.
