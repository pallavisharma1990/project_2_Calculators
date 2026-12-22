def _hover_color(color):
    if not isinstance(color, str) or len(color) != 7 or not color.startswith("#"):
        return color

    try:
        channels = [int(color[index:index + 2], 16) for index in (1, 3, 5)]
    except ValueError:
        return color

    lighter = [
        round(channel + (255 - channel) * 0.12)
        for channel in channels
    ]
    return "#{:02x}{:02x}{:02x}".format(*lighter)


def add_hover_effect(widget):
    normal_background = widget.cget("bg")
    normal_foreground = widget.cget("fg")
    hover_background = widget.cget("activebackground")
    hover_foreground = widget.cget("activeforeground")

    if hover_background == normal_background:
        hover_background = _hover_color(normal_background)
    if not hover_foreground:
        hover_foreground = normal_foreground

    widget.bind(
        "<Enter>",
        lambda _event: widget.configure(
            bg=hover_background,
            fg=hover_foreground
        ),
        add="+"
    )
    widget.bind(
        "<Leave>",
        lambda _event: widget.configure(
            bg=normal_background,
            fg=normal_foreground
        ),
        add="+"
    )
