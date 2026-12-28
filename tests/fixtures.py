"""Independent checks for examples with known boundary cases."""
from pathlib import Path
from contextlib import redirect_stdout
import io

def check(name, sample, expected):
    path, = Path('projects').rglob(name+'.py')
    try:
        with redirect_stdout(io.StringIO()) as output:
            exec(path.read_text(), {'input':lambda:sample})
    except ValueError:
        assert expected is None, name
    else:
        assert output.getvalue().strip()==expected,(name,output.getvalue())

check('calendar_leap_rule','1900','False')
check('calendar_leap_rule','2000','True')
check('seconds_to_stopwatch','0','00:00:00')
check('fair_bill_cents','101 2','[51, 50]')
check('2048_left_swipe','2 2 2 2','[4, 4, 0, 0]')
check('bowling_frame_scorer','10 '*12,'300')
check('sudoku_solver','1111/..../..../....',None)
check('a_star_grid_pathfinder','.#/#.','No path')
check('a_star_grid_pathfinder','#./..',None)
check('tic_tac_toe_minimax','X........',None)
check('virtual_piano_frequencies','69','69 440.0 Hz')
check('base_converter','0 2','0')
print('12 edge cases passed')
