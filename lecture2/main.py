import flet as ft

def main(page: ft.Page):
    page.title = "Hello IoT"
    page.add(ft.Text("Hello IoT", size=35, color="blue"))

ft.app(main)