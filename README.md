<img align="right" src="web/hero.svg" width="30%" alt="PyLib's smiling terminal">

# PyLib Interactive

**336 runnable Python mini-projects · 14 categories · 26 original scripts**

Turn a number into a maze, let a minimax player pick a move, or play a chord from MIDI notes. Edit the code, run it in your browser and compare it with the sample. No account or Python installation needed.

[**Launch PyLib →**](https://0xshsh.github.io/PyLibProjects/) · [Learning path](https://0xshsh.github.io/PyLibProjects/#path) · [Project directory](DIRECTORY.md) · [Contribute](CONTRIBUTING.md)

[![PyLib checks](https://github.com/0xSHSH/PyLibProjects/actions/workflows/library.yml/badge.svg)](https://github.com/0xSHSH/PyLibProjects/actions/workflows/library.yml)

[![Explore Python projects](screens/library-1440.png)](https://0xshsh.github.io/PyLibProjects/)

## Try this in 60 seconds

1. Open [the cellular automaton](https://0xshsh.github.io/PyLibProjects/#rule_cellular_automaton). Choose **Run** and wait for the Python runtime to load.
2. Change the input from 90 to 110 and press Ctrl + Enter. Look for the patterns that disappear.
3. Open **Challenge & hint** and try your own solution. **Test sample** checks your current code against the original example. **Reset** restores the original code and input.
4. Save a bookmark or download your edited .py file before leaving. Bookmarks remember projects, not code edits.

<p><img src="screens/editor-1440.png" width="76%" alt="Python editor and output on desktop"> <img src="screens/editor-390.png" width="20%" alt="Mobile editor"></p>

## Pick a challenge

| Project | Try changing |
| --- | --- |
| [Maze generator](https://0xshsh.github.io/PyLibProjects/#maze_generator_and_solution) | Change the seed. Stars mark the solution. |
| [Tic-tac-toe AI](https://0xshsh.github.io/PyLibProjects/#tic_tac_toe_minimax) | Enter nine cells with equal X and O counts. A dot means empty. |
| [4×4 Sudoku](https://0xshsh.github.io/PyLibProjects/#sudoku_solver) | Remove one clue and solve again. |
| [A* pathfinding](https://0xshsh.github.io/PyLibProjects/#a_star_grid_pathfinder) | Place walls with # and separate rows with /. |
| [Piano](https://0xshsh.github.io/PyLibProjects/#virtual_piano_frequencies) | Enter 60 63 67 and click Play notes. |
| [Pixel art](https://0xshsh.github.io/PyLibProjects/#pixel_art_editor) | Paint with R, B and G. Separate rows with /. |
| [K-means](https://0xshsh.github.io/PyLibProjects/#one_dimensional_k_means) | Add an outlier to the two clusters. |

## What is included

- **336 new standalone scripts.** Each has a sample input, output snapshot and extension challenge. Sizes range from short formulas to complete algorithms. Graphics use text grids. Several game projects are solvers, move simulators or scoring tools.
- **26 [original files](https://0xshsh.github.io/PyLibProjects/#archive).** These are preserved as source references. Some need local files, a GUI or external accounts. They are excluded from the browser suite. Review before running and never hardcode credentials.
- **30 and 100 day paths.** Each first sample pass earns 10 XP. Daily challenges and streaks use UTC. Progress, recent projects and bookmarks stay in browser storage. A sample pass is one check, not proof for all possible inputs.
- **Local Python.** Pyodide 0.27.7 loads from the site on first use. A worker runs code with a six-second execution limit and a 32,000-character output limit. Stop terminates it. Avoid huge inputs and run only code you trust. A worker is not a security sandbox. No server executes your Python.

## Local development

Use Python 3.12. Run a standalone project and enter the example from its first line.

~~~sh
python projects/games/maze_generator_and_solution.py
~~~

To serve the full playground, use Node.js with npm and a POSIX shell.

~~~sh
python build.py
python tests/fixtures.py
mkdir -p dist/runtime
npm pack pyodide@0.27.7 --silent
tar -xzf pyodide-0.27.7.tgz --strip-components=1 -C dist/runtime
python -m http.server 8123 --bind 127.0.0.1 -d dist
~~~

Open [localhost](http://127.0.0.1:8123/). In another terminal run the Chromium checks.

~~~sh
python -m pip install playwright
python -m playwright install chromium
python tests/browser.py
~~~

The build executes the catalog. Review changes before running unfamiliar branches. Pull requests run checks with read-only repository permissions. Main branch updates deploy to GitHub Pages after checks pass and repeat the browser suite on the public URL.

## Community

[Contributor guide](CONTRIBUTING.md) · [Contributors](https://github.com/0xSHSH/PyLibProjects/graphs/contributors) · [Report an issue](https://github.com/0xSHSH/PyLibProjects/issues/new/choose)

PyLib Interactive by **Shanmukh Sharma**.


---

If you found this repository useful, you can support [Shanmukh Sharma’s open-source work](https://buymeacoffee.com/shanmukhsharma).

[![Buy me a coffee](https://img.shields.io/badge/Buy_me_a_coffee-FFDD00?style=flat-square&logo=buymeacoffee&logoColor=000000)](https://buymeacoffee.com/shanmukhsharma)
