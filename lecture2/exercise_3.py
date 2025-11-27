import flet as ft

def main(page: ft.Page):
    # Set page title and theme
    page.title = "Text fields, Button, Column and Dialog"
    page.theme_mode = "light"

    # Text fields
    name_field = ft.TextField(label="Name", width=300)
    university_field = ft.TextField(label="University", width=300)

    # Column to display printed messages
    output_column = ft.Column()

    # Dialog setup with placeholder content
    dialog_text = ft.Text("")  # this will be updated later
    dlg = ft.AlertDialog(content=dialog_text)
    page.overlay.append(dlg)

    # Function to print to list
    def print_list(e):
        if name_field.value and university_field.value:
            output = f"Hello {name_field.value} from {university_field.value}"
            output_column.controls.append(ft.Text(output))
            page.update()

    # Function to show dialog
    def print_dialog(e):
        if name_field.value and university_field.value:
            dialog_text.value = f"Hello {name_field.value} from {university_field.value}"
            dlg.open = True
            page.update()

    # Buttons
    btn_list = ft.ElevatedButton(text="Print List", on_click=print_list)
    btn_dialog = ft.ElevatedButton(text="Print Dialog", on_click=print_dialog)

    # Add everything to the page
    page.add(
        name_field,
        university_field,
        ft.Row([btn_list, btn_dialog]),
        output_column
    )

# Run the app
ft.app(target=main)
