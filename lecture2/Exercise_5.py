import flet as ft

def main(page: ft.Page):
    page.title = "Course Event App"
    page.window_width = 500
    page.window_height = 700

    user_data = {}

    # ---------- LOGIN PAGE ----------
    def login_view():
        email = ft.TextField(label="Email", width=300)
        password = ft.TextField(label="Password", password=True, width=300)
        error_msg = ft.Text("", color="red")

        def login_clicked(e):
            if not email.value or not password.value:
                error_msg.value = "Please enter both email and password."
                page.update()
            else:
                page.go("/home")

        return ft.View(
            "/",
            [
                ft.AppBar(title=ft.Text("Login Page")),
                ft.Column(
                    [
                        ft.Text("Welcome! Please log in", size=20, weight="bold"),
                        email,
                        password,
                        ft.ElevatedButton("Login", on_click=login_clicked),
                        error_msg,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
        )

    # ---------- HOME PAGE ----------
    def home_view():
        def go_to_form(e):
            page.go("/form")

        return ft.View(
            "/home",
            [
                ft.AppBar(title=ft.Text("Home Page")),
                ft.Column(
                    [
                        ft.Text("Welcome to Course Event App", size=24, weight="bold"),
                        ft.ElevatedButton("Go to Form", on_click=go_to_form),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
        )

    # ---------- FORM PAGE ----------
    def form_view():
        name = ft.TextField(label="Full Name", width=300)
        dob = ft.TextField(label="Date of Birth", width=300, read_only=True)

        gender = ft.RadioGroup(
            content=ft.Row([
                ft.Radio(value="Male", label="Male"),
                ft.Radio(value="Female", label="Female"),
                ft.Radio(value="Other", label="Other"),
            ])
        )

        address = ft.TextField(label="Address", width=300, multiline=True)
        country = ft.Dropdown(
            label="Country",
            width=300,
            options=[
                ft.dropdown.Option("USA"),
                ft.dropdown.Option("Canada"),
                ft.dropdown.Option("UK"),
                ft.dropdown.Option("India"),
                ft.dropdown.Option("Australia"),
            ],
        )

        # ---------- Date Picker ----------
        def pick_date(e):
            def on_date_selected(e):
                if e.control.value:
                    dob.value = e.control.value.strftime("%Y-%m-%d")
                    page.update()

            date_picker = ft.DatePicker(on_change=on_date_selected)
            page.overlay.append(date_picker)
            date_picker.open = True    # ✅ Correct way to open
            page.update()

        # ---------- Submit Form ----------
        def submit_form(e):
            user_data["name"] = name.value
            user_data["dob"] = dob.value
            user_data["gender"] = gender.value
            user_data["address"] = address.value
            user_data["country"] = country.value
            page.go("/details")

        return ft.View(
            "/form",
            [
                ft.AppBar(title=ft.Text("Form Page")),
                ft.Column(
                    [
                        name,
                        ft.Row(
                            [
                                dob,
                                ft.IconButton(ft.Icons.CALENDAR_MONTH, on_click=pick_date),
                            ]
                        ),
                        ft.Text("Gender:", size=16, weight="bold"),  # neatly above radios
                        gender,
                        address,
                        country,
                        ft.ElevatedButton("Submit", on_click=submit_form),
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
        )

    # ---------- DETAILS PAGE ----------
    def details_view():
        card = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Text("User Details", size=20, weight="bold"),
                        ft.Text(f"Name: {user_data.get('name', '')}"),
                        ft.Text(f"DOB: {user_data.get('dob', '')}"),
                        ft.Text(f"Gender: {user_data.get('gender', '')}"),
                        ft.Text(f"Address: {user_data.get('address', '')}"),
                        ft.Text(f"Country: {user_data.get('country', '')}"),
                    ],
                    spacing=5,
                ),
                padding=20,
                width=300,
            )
        )

        return ft.View(
            "/details",
            [
                ft.AppBar(title=ft.Text("Details Page")),
                ft.Column(
                    [
                        ft.Text("Here are your entered details:", size=16),
                        card,
                        ft.ElevatedButton("Back to Home", on_click=lambda e: page.go("/home")),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
        )

    # ---------- ROUTING ----------
    def route_change(route):
        page.views.clear()

        if page.route == "/":
            page.views.append(login_view())
        elif page.route == "/home":
            page.views.append(home_view())
        elif page.route == "/form":
            page.views.append(form_view())
        elif page.route == "/details":
            page.views.append(details_view())

        page.update()

    def view_pop(view):
        page.views.pop()
        if page.views:
            page.go(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go("/")  # start at login

ft.app(target=main)
