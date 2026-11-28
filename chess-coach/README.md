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
| `netlify.toml` | No build step; cache headers for the engine and the page. |

If Stockfish 19 doesn't start (for example on iOS 15 or older), the app falls back to Stockfish 10 from cdnjs.

## Moving pieces

Drag a piece, or tap it and then tap a square. In Review that starts your own line from the current position, and each move in it is rated the same way as game moves. In Coach it checks your answer to a position where you went wrong. Pawns always promote to a queen.

## Deploy

```sh
netlify deploy --prod --dir . --site 15f54cdf-18d0-4974-bb65-87c44732bd72
```

## Testing the core logic

Everything between the `CORE` markers is pure JavaScript with no DOM access, so it can be pulled out and run in Node.

## Credits

Pieces: cburnett set from Lichess (CC BY-SA 3.0). Engine: Stockfish (GPLv3) via stockfish.js. Not affiliated with Chess.com or Lichess.
