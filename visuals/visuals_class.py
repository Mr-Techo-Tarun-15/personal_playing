class Visuals:
    def __init__(self, visuals: tuple[str, ...]):
        self.visuals = visuals
                
    def format_visual(self, params: tuple[int, ...]) -> None:
        formatted_visuals = []
        for visual in self.visuals:
            formatted_visuals.append(visual.format(*params))
        self.visuals = tuple(formatted_visuals)