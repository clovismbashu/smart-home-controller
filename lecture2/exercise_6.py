import flet as ft
import asyncio


class CountdownTimer:
    def __init__(self, label, start_value=10):
        self.label = label
        self.start_value = start_value
        self.remaining = start_value
        self.running = False
        self.task = None

        # UI elements
        self.time_text = ft.Text(f"Remaining: {self.remaining} s")
        self.progress = ft.ProgressRing(value=0)
        self.start_btn = ft.ElevatedButton("Start")
        self.pause_btn = ft.ElevatedButton("Pause")
        self.reset_btn = ft.ElevatedButton("Reset")

        self.view = ft.Column(
            [
                ft.Text(self.label, size=20, weight="bold"),
                self.time_text,
                self.progress,
                ft.Row([self.start_btn, self.pause_btn, self.reset_btn]),
            ],
            alignment="center",
            horizontal_alignment="center",
        )

        # Bind button events
        self.start_btn.on_click = self.start_timer
        self.pause_btn.on_click = self.pause_timer
        self.reset_btn.on_click = self.reset_timer

    async def start_timer(self, e):
        if not self.running:
            self.running = True
            self.task = asyncio.create_task(self.run_timer())

    async def run_timer(self):
        while self.running and self.remaining > 0:
            await asyncio.sleep(1)
            self.remaining -= 1
            self.update_display()
        if self.remaining == 0:
            self.running = False
            self.update_display()

    def pause_timer(self, e):
        self.running = False

    def reset_timer(self, e):
        self.running = False
        self.remaining = self.start_value
        self.update_display()

    def update_display(self):
        self.time_text.value = f"Remaining: {self.remaining} s"
        self.progress.value = (self.start_value - self.remaining) / self.start_value
        self.progress.update()
        self.time_text.update()


async def main(page: ft.Page):
    page.title = "Async Countdown Timers"
    page.horizontal_alignment = "center"
    page.vertical_alignment = "center"

    # Create timers
    timer1 = CountdownTimer("Timer 1", 15)
    timer2 = CountdownTimer("Timer 2", 10)
    timer3 = CountdownTimer("Timer 3", 5)

    content = ft.Container()

    # Function to switch timers
    def show_timer(index):
        if index == 0:
            content.content = timer1.view
        elif index == 1:
            content.content = timer2.view
        else:
            content.content = timer3.view
        page.update()

    # Navigation drawer
    drawer = ft.NavigationDrawer(
        controls=[
            ft.NavigationDrawerDestination(icon=ft.Icons.TIMER, label="Timer 1"),
            ft.NavigationDrawerDestination(icon=ft.Icons.TIMER_OUTLINED, label="Timer 2"),
            ft.NavigationDrawerDestination(icon=ft.Icons.HOURGLASS_BOTTOM, label="Timer 3"),
        ],
        on_change=lambda e: show_timer(e.control.selected_index),
    )

    page.drawer = drawer

    # Drawer open handler
    def open_drawer(e):
        page.drawer.open = True
        page.update()

    # Menu button
    menu_button = ft.IconButton(icon=ft.Icons.MENU, on_click=open_drawer)

    # Layout
    page.add(
        ft.Column(
            [
                ft.Row([menu_button, ft.Text("Async Countdown Timer", size=24, weight="bold")]),
                content,
            ],
            expand=True,
            alignment="center",
            horizontal_alignment="center",
        )
    )

    # Show first timer by default
    show_timer(0)


ft.app(target=main)
