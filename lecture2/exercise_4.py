import flet as ft


def main(page: ft.Page):
    page.title = "Multi-Counter App"
    page.window_width = 900
    page.window_height = 520
    page.padding = 20

    counters_column = ft.Column(spacing=18, expand=True)

    name_field = ft.TextField(hint_text="Enter counter name",
                              expand=True,
                              border_radius=10,
                              height=50)

    def make_counter_row(counter_name: str):
        # mutable state stored in a dict so closures can modify it
        state = {"value": 0}

        value_text = ft.TextField(
            value=str(state["value"]),
            width=60,
            text_align=ft.TextAlign.CENTER,
            read_only=True,
            border_radius=6
        )

        def dec(e):
            state["value"] -= 1
            value_text.value = str(state["value"])
            page.update()

        def inc(e):
            state["value"] += 1
            value_text.value = str(state["value"])
            page.update()

        def delete(e):
            counters_column.controls.remove(row)
            page.update()

        row = ft.Row(
            controls=[
                ft.Container(ft.Text(counter_name), width=300),
                ft.IconButton(ft.Icons.REMOVE, on_click=dec, tooltip="Decrement"),
                value_text,
                ft.IconButton(ft.Icons.ADD, on_click=inc, tooltip="Increment"),
                ft.IconButton(ft.Icons.DELETE, on_click=delete, tooltip="Delete"),
            ],
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )

        return row

    def add_counter(e):
        name = (name_field.value or "").strip()
        if not name:
            # ignore empty names (alternatively you could show a snack bar)
            return
        row = make_counter_row(name)
        counters_column.controls.append(row)
        name_field.value = ""
        page.update()

    name_field.on_submit = add_counter

    add_button = ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=add_counter, tooltip="Add counter")

    top_row = ft.Row(
        controls=[
            name_field,
            ft.Container(add_button, padding=ft.padding.only(left=12))
        ],
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )

    page.add(ft.Column([top_row, ft.Divider(), counters_column], expand=True))


if __name__ == "__main__":
    ft.app(target=main)
