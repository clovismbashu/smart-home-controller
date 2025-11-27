import flet as ft

def main(page: ft.Page):
    page.title = "Flet counter with 2^n increment/decrement"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    txt_number = ft.TextField(value="0", text_align=ft.TextAlign.RIGHT, width=100)

    # Initialize counters for exponent n
    inc_n = 0  # For increment
    dec_n = 0  # For decrement

    def minus_click(e):
        nonlocal dec_n
        value = int(txt_number.value)
        value -= 2 ** dec_n
        dec_n += 1
        txt_number.value = str(value)
        page.update()

    def plus_click(e):
        nonlocal inc_n
        value = int(txt_number.value)
        value += 2 ** inc_n
        inc_n += 1
        txt_number.value = str(value)
        page.update()

    page.add(
        ft.Row(
            [
                ft.IconButton(ft.Icons.REMOVE, on_click=minus_click),
                txt_number,
                ft.IconButton(ft.Icons.ADD, on_click=plus_click),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        )
    )

ft.app(main)
