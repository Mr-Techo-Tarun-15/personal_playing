def ok_from_visual_colors(colors: list[str]) -> str:
    if "red" in colors:
        return "HA"
    elif "yellow" in colors:
        return "WA"
    else:
        return "OK"