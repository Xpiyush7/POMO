from textual.app import App
from textual.widgets import Static, Button

FOCUS = 25 * 60


class Pomodoro(App):
     def compose(self):
          yield Static("Focus", id="mode")
          yield Static("25:00", id="clock")
          yield Static("Ready", id="status")
          yield Button("Start", id="start")
          yield Button("Pause", id="pause")
          yield Button("Resume", id="resume")
          yield Button("Reset", id="reset")

     def on_mount(self):
          self.remaining = FOCUS 
          self.running = False
          self.paused = False
          self.set_interval(1, self.tick)
          self.refresh_clock()

     def refresh_clock(self):
          minutes = self.remaining // 60
          seconds = self.remaining % 60
          clock = f"{minutes:02d}:{seconds:02d}"
          self.query_one("#clock", Static).update(clock)

     def tick(self):
          if not self.running:
               return
          self.remaining -= 1
          if self.remaining == 0:
               self.running = False
               self.query_one("#status", Static).update("Done")
          self.refresh_clock()

     def on_button_pressed(self, event: Button.Pressed):
          button = event.button.id
          status = self.query_one("#status", Static)
          if button == "start" and self.remaining > 0 and not self.paused:
               self.running = True
               status.update("Running")
          elif button == "pause" and self.running:
               self.running = False
               self.paused = True
               status.update("Paused")
          elif button == "resume" and self.paused:
               self.paused = False
               self.running = True
               status.update("Running")
          elif button == "reset":
               self.remaining = FOCUS
               self.paused = False
               status.update("Ready")
               self.refresh_clock()


if __name__ == "__main__":
     Pomodoro().run()