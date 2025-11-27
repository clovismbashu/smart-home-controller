import flet as ft
from datetime import datetime, timedelta

def main(page: ft.Page):
    page.title = "AVIS - Car Rental"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.scroll = "auto"
    page.bgcolor = ft.Colors.GREY_50
    
    # State variables
    pickup_location = ft.Ref[ft.TextField]()
    pickup_date = ft.Ref[ft.TextField]()
    pickup_time = ft.Ref[ft.TextField]()
    return_date = ft.Ref[ft.TextField]()
    return_time = ft.Ref[ft.TextField]()
    
    def select_car_clicked(e):
        location = pickup_location.current.value if pickup_location.current.value else "Not specified"
        print(f"Location: {location}")
        print(f"Pickup: {pickup_date.current.value} at {pickup_time.current.value}")
        print(f"Return: {return_date.current.value} at {return_time.current.value}")
        page.snack_bar = ft.SnackBar(
            content=ft.Text("Searching for available cars...", color=ft.Colors.WHITE),
            bgcolor=ft.Colors.RED_600
        )
        page.snack_bar.open = True
        page.update()
    
    def nav_button_clicked(e):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(f"Navigating to {e.control.text}", color=ft.Colors.WHITE),
            bgcolor=ft.Colors.BLUE_600
        )
        page.snack_bar.open = True
        page.update()
    
    # Top utility bar
    utility_bar = ft.Container(
        content=ft.Row(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.LANGUAGE, size=16, color=ft.Colors.GREY_600),
                        ft.Text("English (US)", size=12, color=ft.Colors.GREY_600),
                    ],
                    spacing=5,
                ),
                ft.Row(
                    [
                        ft.TextButton("AVIS PREFERRED", on_click=nav_button_clicked, 
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_700)),
                        ft.Container(width=1, height=16, bgcolor=ft.Colors.GREY_300),
                        ft.TextButton("BUSINESS RENTALS", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_700)),
                        ft.Container(width=1, height=16, bgcolor=ft.Colors.GREY_300),
                        ft.TextButton("CAR SALES", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_700)),
                    ],
                    spacing=10,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=8),
        bgcolor=ft.Colors.GREY_100,
    )
    
    # Main Navigation Bar
    nav_bar = ft.Container(
        content=ft.Row(
            [
                ft.Text("AVIS", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.RED_600),
                ft.Row(
                    [
                        ft.TextButton("RESERVATIONS", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_800)),
                        ft.TextButton("OFFERS", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_800)),
                        ft.TextButton("LOCATIONS", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_800)),
                        ft.TextButton("CARS & SERVICES", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_800)),
                        ft.TextButton("HELP", on_click=nav_button_clicked,
                                     style=ft.ButtonStyle(color=ft.Colors.GREY_800)),
                    ],
                    spacing=5,
                ),
                ft.Row(
                    [
                        ft.OutlinedButton("SIGN UP", on_click=nav_button_clicked,
                                         style=ft.ButtonStyle(
                                             color=ft.Colors.RED_600,
                                             side=ft.BorderSide(2, ft.Colors.RED_600)
                                         )),
                        ft.ElevatedButton("LOG IN", on_click=nav_button_clicked,
                                         bgcolor=ft.Colors.RED_600,
                                         color=ft.Colors.WHITE),
                    ],
                    spacing=10,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=15),
        bgcolor=ft.Colors.WHITE,
    )
    
    # Hero Section with Search
    hero_section = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "FIND YOUR BEST CAR RENTAL WITH AVIS",
                    size=42,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=40),
                # Search Form Card
                ft.Container(
                    content=ft.Column(
                        [
                            # Location
                            ft.Row(
                                [
                                    ft.TextField(
                                        ref=pickup_location,
                                        label="Pick-up Location",
                                        hint_text="City, Airport, Address, Attraction or Zip Code",
                                        prefix_icon=ft.Icons.LOCATION_ON,
                                        expand=True,
                                        border_color=ft.Colors.GREY_400,
                                        focused_border_color=ft.Colors.RED_600,
                                    ),
                                ],
                            ),
                            ft.Container(height=15),
                            # Date and Time Row
                            ft.Row(
                                [
                                    # Pickup Date
                                    ft.TextField(
                                        ref=pickup_date,
                                        label="Pick-up Date",
                                        value=(datetime.now() + timedelta(days=1)).strftime("%m/%d/%Y"),
                                        prefix_icon=ft.Icons.CALENDAR_TODAY,
                                        expand=True,
                                        border_color=ft.Colors.GREY_400,
                                        focused_border_color=ft.Colors.RED_600,
                                    ),
                                    # Pickup Time
                                    ft.TextField(
                                        ref=pickup_time,
                                        label="Time",
                                        value="12:00 PM",
                                        prefix_icon=ft.Icons.ACCESS_TIME,
                                        expand=True,
                                        border_color=ft.Colors.GREY_400,
                                        focused_border_color=ft.Colors.RED_600,
                                    ),
                                    # Return Date
                                    ft.TextField(
                                        ref=return_date,
                                        label="Return Date",
                                        value=(datetime.now() + timedelta(days=3)).strftime("%m/%d/%Y"),
                                        prefix_icon=ft.Icons.CALENDAR_TODAY,
                                        expand=True,
                                        border_color=ft.Colors.GREY_400,
                                        focused_border_color=ft.Colors.RED_600,
                                    ),
                                    # Return Time
                                    ft.TextField(
                                        ref=return_time,
                                        label="Time",
                                        value="12:00 PM",
                                        prefix_icon=ft.Icons.ACCESS_TIME,
                                        expand=True,
                                        border_color=ft.Colors.GREY_400,
                                        focused_border_color=ft.Colors.RED_600,
                                    ),
                                ],
                                spacing=15,
                            ),
                            ft.Container(height=15),
                            # Options Row
                            ft.Row(
                                [
                                    ft.TextButton(
                                        "Enter a Discount Code",
                                        icon=ft.Icons.LOYALTY,
                                        style=ft.ButtonStyle(color=ft.Colors.BLUE_700),
                                    ),
                                    ft.TextButton(
                                        "Select My Car",
                                        icon=ft.Icons.DIRECTIONS_CAR,
                                        style=ft.ButtonStyle(color=ft.Colors.BLUE_700),
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.START,
                            ),
                            ft.Container(height=10),
                            # Search Button
                            ft.Row(
                                [
                                    ft.ElevatedButton(
                                        "SELECT MY CAR",
                                        on_click=select_car_clicked,
                                        bgcolor=ft.Colors.BLACK,
                                        color=ft.Colors.WHITE,
                                        height=55,
                                        width=300,
                                        style=ft.ButtonStyle(
                                            text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                                        ),
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                        ],
                    ),
                    bgcolor=ft.Colors.WHITE,
                    padding=35,
                    border_radius=10,
                    width=900,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=70),
        bgcolor=ft.Colors.RED_700,
    )
    
    # Offers Section
    offers_section = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "SPECIAL OFFERS",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.GREY_900,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=30),
                ft.Row(
                    [
                        # Offer Card 1
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Container(
                                        content=ft.Icon(ft.Icons.LOCAL_OFFER, 
                                                       color=ft.Colors.RED_600, size=40),
                                        padding=20,
                                    ),
                                    ft.Text("Weekend Special", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=10),
                                    ft.Text("Save up to 35% on weekend rentals", 
                                           size=14, color=ft.Colors.GREY_600,
                                           text_align=ft.TextAlign.CENTER),
                                    ft.Container(height=15),
                                    ft.TextButton("LEARN MORE", 
                                                 style=ft.ButtonStyle(color=ft.Colors.RED_600)),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            bgcolor=ft.Colors.WHITE,
                            padding=25,
                            border_radius=10,
                            border=ft.border.all(1, ft.Colors.GREY_300),
                            expand=True,
                        ),
                        # Offer Card 2
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Container(
                                        content=ft.Icon(ft.Icons.CARD_GIFTCARD, 
                                                       color=ft.Colors.RED_600, size=40),
                                        padding=20,
                                    ),
                                    ft.Text("Amazon Benefits", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=10),
                                    ft.Text("Earn 10% back in Amazon Gift Cards", 
                                           size=14, color=ft.Colors.GREY_600,
                                           text_align=ft.TextAlign.CENTER),
                                    ft.Container(height=15),
                                    ft.TextButton("LEARN MORE", 
                                                 style=ft.ButtonStyle(color=ft.Colors.RED_600)),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            bgcolor=ft.Colors.WHITE,
                            padding=25,
                            border_radius=10,
                            border=ft.border.all(1, ft.Colors.GREY_300),
                            expand=True,
                        ),
                        # Offer Card 3
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Container(
                                        content=ft.Icon(ft.Icons.STAR, 
                                                       color=ft.Colors.RED_600, size=40),
                                        padding=20,
                                    ),
                                    ft.Text("Avis Preferred", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=10),
                                    ft.Text("Skip the counter and earn rewards", 
                                           size=14, color=ft.Colors.GREY_600,
                                           text_align=ft.TextAlign.CENTER),
                                    ft.Container(height=15),
                                    ft.TextButton("JOIN NOW", 
                                                 style=ft.ButtonStyle(color=ft.Colors.RED_600)),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            bgcolor=ft.Colors.WHITE,
                            padding=25,
                            border_radius=10,
                            border=ft.border.all(1, ft.Colors.GREY_300),
                            expand=True,
                        ),
                    ],
                    spacing=25,
                ),
            ],
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=60),
        bgcolor=ft.Colors.GREY_50,
    )
    
    # Why Choose Avis Section
    features_section = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "WHY CHOOSE AVIS",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.GREY_900,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=30),
                ft.Row(
                    [
                        # Feature 1
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(ft.Icons.VERIFIED_USER, 
                                           color=ft.Colors.RED_600, size=50),
                                    ft.Container(height=15),
                                    ft.Text("Trusted Service", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=8),
                                    ft.Text("Over 75 years of car rental excellence", 
                                           size=14, color=ft.Colors.GREY_600, 
                                           text_align=ft.TextAlign.CENTER),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=25,
                            expand=True,
                        ),
                        # Feature 2
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(ft.Icons.LOCATION_ON, 
                                           color=ft.Colors.RED_600, size=50),
                                    ft.Container(height=15),
                                    ft.Text("Worldwide Locations", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=8),
                                    ft.Text("5,000+ locations in 165 countries", 
                                           size=14, color=ft.Colors.GREY_600, 
                                           text_align=ft.TextAlign.CENTER),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=25,
                            expand=True,
                        ),
                        # Feature 3
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(ft.Icons.DIRECTIONS_CAR, 
                                           color=ft.Colors.RED_600, size=50),
                                    ft.Container(height=15),
                                    ft.Text("Premium Fleet", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=8),
                                    ft.Text("Latest models and eco-friendly options", 
                                           size=14, color=ft.Colors.GREY_600, 
                                           text_align=ft.TextAlign.CENTER),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=25,
                            expand=True,
                        ),
                        # Feature 4
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(ft.Icons.SUPPORT_AGENT, 
                                           color=ft.Colors.RED_600, size=50),
                                    ft.Container(height=15),
                                    ft.Text("24/7 Support", size=20, 
                                           weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_900),
                                    ft.Container(height=8),
                                    ft.Text("Always here to help when you need us", 
                                           size=14, color=ft.Colors.GREY_600, 
                                           text_align=ft.TextAlign.CENTER),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=25,
                            expand=True,
                        ),
                    ],
                    spacing=0,
                ),
            ],
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=60),
        bgcolor=ft.Colors.WHITE,
    )
    
    # Footer
    footer = ft.Container(
        content=ft.Column(
            [
                ft.Divider(color=ft.Colors.GREY_700, height=1),
                ft.Container(height=20),
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text("ABOUT AVIS", size=14, weight=ft.FontWeight.BOLD, 
                                       color=ft.Colors.WHITE),
                                ft.Container(height=10),
                                ft.TextButton("About Us", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("Careers", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("Site Map", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                            ],
                            expand=True,
                        ),
                        ft.Column(
                            [
                                ft.Text("PRODUCTS & SERVICES", size=14, weight=ft.FontWeight.BOLD, 
                                       color=ft.Colors.WHITE),
                                ft.Container(height=10),
                                ft.TextButton("Car Rental", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("Products", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("Programs", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                            ],
                            expand=True,
                        ),
                        ft.Column(
                            [
                                ft.Text("CUSTOMER SERVICE", size=14, weight=ft.FontWeight.BOLD, 
                                       color=ft.Colors.WHITE),
                                ft.Container(height=10),
                                ft.TextButton("Contact Us", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("FAQ", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                                ft.TextButton("Terms & Conditions", style=ft.ButtonStyle(color=ft.Colors.GREY_400)),
                            ],
                            expand=True,
                        ),
                        ft.Column(
                            [
                                ft.Text("FOLLOW US", size=14, weight=ft.FontWeight.BOLD, 
                                       color=ft.Colors.WHITE),
                                ft.Container(height=10),
                                ft.Row(
                                    [
                                        ft.IconButton(ft.Icons.FACEBOOK, icon_color=ft.Colors.WHITE),
                                        ft.IconButton(ft.Icons.ALBUM, icon_color=ft.Colors.WHITE),
                                        ft.IconButton(ft.Icons.ONETWOTHREE, icon_color=ft.Colors.WHITE),
                                    ],
                                ),
                            ],
                            expand=True,
                        ),
                    ],
                    spacing=40,
                ),
                ft.Container(height=20),
                ft.Divider(color=ft.Colors.GREY_700, height=1),
                ft.Container(height=15),
                ft.Text(
                    "© 2025 Avis Rent A Car System, LLC. All rights reserved.",
                    size=12,
                    color=ft.Colors.GREY_400,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=15),
            ],
        ),
        padding=ft.padding.symmetric(horizontal=40, vertical=30),
        bgcolor=ft.Colors.GREY_900,
    )
    
    # Add all sections to page
    page.add(
        ft.Column(
            [
                utility_bar,
                nav_bar,
                hero_section,
                offers_section,
                features_section,
                footer,
            ],
            spacing=0,
        )
    )

ft.app(target=main)