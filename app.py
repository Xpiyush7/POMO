from textual.app import App
from textual.widgets import Static


class Pomodoro(App):
     def compose(self):
          yield Static("Focus", id="mode")
          yield Static("25:00", id="clock")


if __name__ == "__main__":
     Pomodoro().run()