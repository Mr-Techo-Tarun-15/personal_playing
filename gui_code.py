"""
DISCLAIMER!
THIS CODE IS NOT MINE! SOME ABSOLUTE GENIUS MADE IT, BUT I CANNOT REMEMBER HIS, HER, OR THEIR NAME!
PLEASE KEEP THIS IN MIND WHEN VIEWING, AND PLEASE TRY TO FIND THE ORIGINAL PERSON!

Thanks!
"""

import curses

def menu(title: str, classes: list[str], color: str = 'white') -> int:
    def character(stdscr):
        curses.curs_set(0)
        stdscr.keypad(True)
        curses.start_color()

        icol = {
            1: 'red', 2: 'green', 3: 'yellow', 4: 'blue',
            5: 'magenta', 6: 'cyan', 7: 'white'
        }
        col = {v: k for k, v in icol.items()}

        bc = curses.COLOR_BLACK
        curses.init_pair(1, 7, bc)               # normal
        curses.init_pair(2, col.get(color, 7), bc)  # highlighted

        normal = curses.color_pair(1)
        highlighted = curses.color_pair(2)

        option = 0
        c = 0

        while c != 10:  # Enter key
            stdscr.erase()
            stdscr.addstr(0, 0, title, normal)

            y = 2
            x = 0
            row_spacing = 1
            col_spacing = 4

            height, width = stdscr.getmaxyx()

            for i, text in enumerate(classes):
                label = f"> {text} "
                attr = highlighted if i == option else normal

                # wrap to next line if it won't fit
                if x + len(label) >= width:
                    y += row_spacing
                    x = 0

                stdscr.addstr(y, x, label, attr)
                x += len(label) + col_spacing


            c = stdscr.getch()
            if c == curses.KEY_LEFT and option > 0:
                option -= 1
            elif c == curses.KEY_RIGHT and option < len(classes) - 1:
                option += 1

        return option

    return curses.wrapper(character)
