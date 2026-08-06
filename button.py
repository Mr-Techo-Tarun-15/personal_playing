import curses, sys, textwrap
from agent_code.agent import call_agent
from time import sleep


def is_point_in_button(mx, my, start_y, start_x, button_width, button_height):
    return start_x <= mx < start_x + button_width and start_y <= my < start_y + button_height


def build_summary_message(terminal_width, terminal_height, working_directory):
    return call_agent(terminal_width, terminal_height, working_directory=working_directory)


def new_button(
    stdscr, 
    title: str = "BUTTON", 
    output_sequence: list[str] = ["MISSING DIAGNOSTIC OUTPUT", "TRY AGAIN"],
    visuals: tuple[str, ...] = ()
    ):
    stdscr.clear()
    curses.curs_set(0)
    curses.mousemask(curses.ALL_MOUSE_EVENTS | curses.REPORT_MOUSE_POSITION)
    
    # 1. Initialize Terminal Colors
    curses.start_color()
    # Syntax: (Pair ID, Text Color, Background Color)
    curses.init_pair(1, curses.COLOR_BLUE, curses.COLOR_BLACK)   # ID 1: Idle Button (Blue)
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)  # ID 2: Activated Button (Green)
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # ID 3: Error/Alert (Red)
    curses.init_pair(4, curses.COLOR_RED, curses.COLOR_BLACK)    # ID 4: Critical (Red)
    curses.init_pair(5, curses.COLOR_WHITE, curses.COLOR_BLACK)  # ID 5: Default Text (White)
    
    # Format the strings
    button_text_menu = f" [ {title} ] "
    active_text_menu = " * ACTIVATED! * "
    
    button_text_exit = " [ EXIT ] "
    active_text_exit = " * EXITING PROGRAM! * "
    
    button_text_summary = " [ SUMMARY ] "
    active_text_summary = " * SUMMARIZING * "
    
    # Automatically calculate dynamic button size
    max_text_len = max(len(button_text_menu), len(active_text_menu))
    width = max_text_len + 4  
    height = 3                
    
    # Get terminal size
    max_y, max_x = stdscr.getmaxyx()
    start_y = max_y - height - 1
    start_x = 2
    exit_start_y = max_y - height - 1
    exit_start_x = max(0, max_x - width)
    mid_start_y = max_y - height - 1
    mid_start_x = 0.5 * max(0, max_x - width)
    center_start_y = max_y - height - 1
    center_start_x = max(0, (max_x - width) // 2)
    
    # Helper: add wrapped text lines and return next y position
    def add_wrapped(y, x, text, width, attr=0):
        for line in text.splitlines():
            if not line:
                stdscr.addstr(y, x, "", attr)
                y += 1
                continue
            wrapped = textwrap.wrap(line, width=width) or [""]
            for wline in wrapped:
                stdscr.addstr(y, x, wline, attr)
                y += 1
        return y

    # Standard header text (use dynamic wrapping)
    cur_y = 0
    cur_y = add_wrapped(cur_y, 2, "Diagnostics Output:", max_x - 4, curses.A_BOLD)
    stdscr.addstr(cur_y, 2, "-" * max(0, max_x - 4), curses.A_BOLD)
    cur_y += 1
    # Title of the current diagnostic (first element is a tuple)
    header_text = output_sequence[0][0] if output_sequence and output_sequence[0] else ""
    cur_y = add_wrapped(cur_y, 2, header_text, max_x - 4, curses.A_BOLD)

    COLOR_INDEX = {
        "green": 2,
        "yellow": 3,
        "red": 4,
    }

    # Print each diagnostic line, wrapping descriptions and truncating results if needed
    for des_res_color in output_sequence[1:]:
        description = des_res_color[0]
        result = des_res_color[1]
        color = des_res_color[2]

        # Reserve space for result on the right; if result is too long, truncate with ellipsis
        available_width = max_x - 6  # margins
        max_result_len = min(len(result), max(0, available_width // 3))
        if len(result) > max_result_len:
            result_display = result[: max(0, max_result_len - 3)] + "..."
        else:
            result_display = result

        # Write description (wrap across most of the width)
        desc_width = max_x - len(result_display) - 6
        if desc_width < 20:
            desc_width = max_x - 4
        prev_y = cur_y
        cur_y = add_wrapped(cur_y, 2, description, desc_width, curses.color_pair(COLOR_INDEX.get(color, 5)))

        # Write the result right-aligned on the same first line if it fits
        result_x = max_x - len(result_display) - 2
        if result_x <= 2:
            # Not enough space; place result on next line left-aligned
            stdscr.addstr(cur_y, 2, result_display, curses.color_pair(COLOR_INDEX.get(color, 5)) | curses.A_BOLD)
            cur_y += 1
        else:
            stdscr.addstr(prev_y, result_x, result_display, curses.color_pair(COLOR_INDEX.get(color, 5)) | curses.A_BOLD | (curses.A_BLINK if color != "green" else 0))

    # Print visuals side-by-side: compute a column width per visual and render row-by-row
    if visuals:
        color = "white"
        
        n = len(visuals)
        gap = 4
        usable_width = max_x - 4
        per_col = max(10, (usable_width - (n - 1) * gap) // n)

        # Prepare wrapped lines for each visual
        wrapped_visuals = []
        max_lines = 0
        for visual in visuals:
            lines = []
            for line in visual.splitlines():
                wrapped = textwrap.wrap(line, width=per_col) or [""]
                lines.extend(wrapped)
            wrapped_visuals.append(lines)
            max_lines = max(max_lines, len(lines))

        # Pad each visual's lines to the same height
        for i in range(n):
            if len(wrapped_visuals[i]) < max_lines:
                wrapped_visuals[i].extend([""] * (max_lines - len(wrapped_visuals[i])))

        # Add a blank separator line before visuals if space allows
        if cur_y < max_y - 1:
            cur_y += 1

        # Render row by row, joining columns with gap spaces
        for row in range(max_lines):
            if cur_y >= max_y - 1:
                break
            cols = []
            for i in range(n):
                cols.append(wrapped_visuals[i][row].ljust(per_col))
            line = (" " * gap).join(cols)
            stdscr.addstr(cur_y, 2, line[: usable_width], curses.color_pair(5))
            cur_y += 1

    # 2. Helper function to draw the button with a specific color scheme
    def draw_button_menu(text_to_print, color_pair_id):
        # Calculate centering offset
        total_padding = (width - 2) - len(text_to_print)
        left_padding = total_padding // 2
        
        # Apply the chosen color pair to the border lines
        stdscr.addstr(start_y, start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.addstr(start_y + 1, start_x, "|", curses.color_pair(color_pair_id))
        
        # Draw the centered text in the same color
        stdscr.addstr(start_y + 1, start_x + 1 + left_padding, text_to_print, curses.color_pair(color_pair_id))
        
        # Draw the right and bottom borders
        stdscr.addstr(start_y + 1, start_x + width - 1, "|", curses.color_pair(color_pair_id))
        stdscr.addstr(start_y + 2, start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.refresh()

    # 3. Draw the initial idle button (using Color Pair 0 - White)
    draw_button_menu(button_text_menu, color_pair_id=0)
    
    def draw_button_exit(text_to_print, color_pair_id):
        # Calculate centering offset
        total_padding = (width - 2) - len(text_to_print)
        left_padding = total_padding // 2

        # Anchor the button to the bottom-right corner of the terminal
        stdscr.addstr(exit_start_y, exit_start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.addstr(exit_start_y + 1, exit_start_x, "|", curses.color_pair(color_pair_id))

        # Draw the centered text in the same color
        stdscr.addstr(exit_start_y + 1, exit_start_x + 1 + left_padding, text_to_print, curses.color_pair(color_pair_id))

        # Draw the right and bottom borders
        stdscr.addstr(exit_start_y + 1, exit_start_x + width - 1, "|", curses.color_pair(color_pair_id))
        stdscr.addstr(exit_start_y + 2, exit_start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.refresh()
        
    draw_button_exit(button_text_exit, color_pair_id=0)

    def draw_button_summary(text_to_print, color_pair_id):
        total_padding = (width - 2) - len(text_to_print)
        left_padding = total_padding // 2

        stdscr.addstr(center_start_y, center_start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.addstr(center_start_y + 1, center_start_x, "|", curses.color_pair(color_pair_id))
        stdscr.addstr(center_start_y + 1, center_start_x + 1 + left_padding, text_to_print, curses.color_pair(color_pair_id))
        stdscr.addstr(center_start_y + 1, center_start_x + width - 1, "|", curses.color_pair(color_pair_id))
        stdscr.addstr(center_start_y + 2, center_start_x, "+" + "-" * (width - 2) + "+", curses.color_pair(color_pair_id))
        stdscr.refresh()

    draw_button_summary(button_text_summary, color_pair_id=0)
    
    # Event loop
    while True:
        key = stdscr.getch()            
        if key == curses.KEY_MOUSE:
            try:
                _, mx, my, _, bstate = curses.getmouse()
                
                # Check boundaries using the dynamic width
                if (start_y <= my < start_y + height) and (start_x <= mx < start_x + width):
                    if bstate & (curses.BUTTON1_CLICKED | curses.BUTTON1_PRESSED):
                        # 4. Redraw the button using Color Pair 2 (Green) upon activation
                        draw_button_menu(active_text_menu, color_pair_id=2)
                        sleep(0.25)
                        break  # Exit the loop after activation
                if (exit_start_y <= my < exit_start_y + height) and (exit_start_x <= mx < exit_start_x + width):
                    if bstate & (curses.BUTTON1_CLICKED | curses.BUTTON1_PRESSED):
                        # 4. Redraw the button using Color Pair 2 (Green) upon activation
                        draw_button_exit(active_text_exit, color_pair_id=2)
                        sleep(0.25)
                        sys.exit()  # Exit the program
                if (center_start_y <= my < center_start_y + height) and (center_start_x <= mx < center_start_x + width):
                    if bstate & (curses.BUTTON1_CLICKED | curses.BUTTON1_PRESSED):
                        stdscr.clear()
                        draw_button_summary(active_text_summary, color_pair_id=2)
                        sleep(0.25)
                        stdscr.addstr(call_agent("/Users/theencryptedmr.tarun.14/Documents/playing"), curses.A_BOLD)
                        draw_button_exit(button_text_exit, color_pair_id=1)
                        sleep(0.25)
                        continue
                
            except Exception:
                pass
            
def execute_new_button(title: str = "TITLE NOT PROVIDED", output_sequence: list[str] = ["MISSING DIAGNOSTIC OUTPUT", "TRY AGAIN"], visuals: tuple[str, ...] = ()):
    curses.wrapper(new_button, title=title, output_sequence=output_sequence, visuals=visuals)