#The goal of that script : TextField → Submit → submit() → Dialog opens → OK → close_dialog() → Dialog closes.

 

import flet as ft #Imports the Flet library, giving access to all UI controls (TextField, AlertDialog, Button, etc.).

 

def main(page: ft.Page):                                    # Defines the main entry point for the app.

                                                            # Every Flet app starts with a function that receives a page object, which represents the application window or web page.

    name = ft.TextField(label="Enter your name", width=300) # Creates a text field where the user can type their name.

                                                            # label is the hint text above the box, width=300 sets the box width in pixels.

                                                            #

 

    # Provide at least content or title at construction

    dlg = ft.AlertDialog(                                   # Creates an AlertDialog object that will pop up later.                                  

        title=ft.Text(""),                                  # Flet requires at least one of title, content, or actions, so we start with empty ft.Text("").

        content=ft.Text(""),                                #  

        actions=[ft.TextButton("OK", on_click=lambda e: close_dialog())],   #Actions=[...] defines buttons at the bottom of the dialog:

    )                                                                       #Here, a single "OK" button calls close_dialog() when clicked.

    page.overlay.append(dlg)  # Adds the dialog to the page’s overlay collection, so it’s ready to display when we set dlg.open = True.

                              # Think of overlay as a “layer above the UI” where dialogs and pop-ups live.

    def close_dialog():     # Defines a helper function to close the dialog when the user clicks "OK".

        dlg.open = False    # dlg.open = False hides it.

        page.update()       # refreshes the UI so the change takes effect.

 

    def submit(e):                      # Defines the function that runs when the "Submit" button is clicked. Updates the dialog:

        dlg.title = ft.Text("Welcome")  # becomes "Welcome".

        dlg.content = ft.Text(f"Hello {name.value or 'friend'}!") # shows "Hello <name>!" (falls back to "friend" if empty).

        dlg.open = True # to show the dialog.

        page.update()   # to apply changes.

 

    page.add(name, ft.ElevatedButton("Submit", on_click=submit)) # Adds the text field and a Submit button to the page.

                                                                 # The on_click event of the button is linked to the submit function above.

 

ft.app(main)            # Tells Flet to run the main() function as the app entry point.

                        # Starts the app and opens a window (or browser if run with --web).

 