import flet as ft
from datetime import datetime
import json


def main(page: ft.Page):
    page.title = "Smart Home Controller - IoT Dashboard"
    page.padding = 20
    page.theme_mode = "light"
    page.window_width = 1000
    page.window_height = 750

    # -------------------------
    # DEVICE STATES
    # -------------------------
    light_on = False
    door_locked = True
    thermostat_value = 22
    fan_speed = 0
    
    # NEW: Security & Automation
    security_mode = "HOME"  # HOME, AWAY, SLEEP
    auto_mode_enabled = False

    # -------------------------
    # LOGS & ANALYTICS
    # -------------------------
    device_logs = {
        "light": [],
        "door": [],
        "thermostat": [],
        "fan": [],
        "security": []
    }

    action_log = []
    power_data = []
    
    # NEW: Energy efficiency tracking
    total_energy_kwh = 0
    session_start = datetime.now()

    # -------------------------
    # POWER & COST CALCULATION
    # -------------------------
    def calc_power():
        """Calculate current power consumption in watts"""
        p = 0
        if light_on:
            p += 20
        if not door_locked:
            p += 5  # Security system active
        p += (thermostat_value - 18) * 2
        p += fan_speed * 10
        return p

    def calc_cost():
        """Calculate estimated monthly cost based on $0.12/kWh"""
        current_watts = calc_power()
        daily_kwh = (current_watts * 24) / 1000
        monthly_kwh = daily_kwh * 30
        return monthly_kwh * 0.12

    # -------------------------
    # UI LABELS TO UPDATE LIVE
    # -------------------------
    light_status = ft.Text(f"Status: OFF")
    door_status = ft.Text(f"Door: LOCKED")
    thermo_status = ft.Text(f"Set point: 22 °C")
    fan_status = ft.Text(f"Fan speed: 0")
    power_consumption_text = ft.Text(f"{calc_power()}W", size=32, weight="bold", color=ft.Colors.GREEN)
    cost_estimate_text = ft.Text(f"Est. ${calc_cost():.2f}/month", size=16)

    def update_power_display():
        """Update power consumption and cost displays"""
        watts = calc_power()
        cost = calc_cost()
        power_consumption_text.value = f"{watts}W"
        cost_estimate_text.value = f"Est. ${cost:.2f}/month"
        
        # Color coding for efficiency
        if watts < 30:
            power_consumption_text.color = ft.Colors.GREEN
        elif watts < 60:
            power_consumption_text.color = ft.Colors.ORANGE
        else:
            power_consumption_text.color = ft.Colors.RED
            
        # Only update if controls are on the page
        try:
            power_consumption_text.update()
            cost_estimate_text.update()
        except:
            pass

    def record(device_key, device_id, action):
        """Enhanced logging with timestamps and analytics"""
        current_time = datetime.now().strftime("%H:%M:%S")
        device_logs[device_key].append(f"{current_time} – {action} (User)")

        action_log.append({
            "time": current_time,
            "device": device_id,
            "action": action,
            "user": "User",
            "power": calc_power()
        })

        power_data.append({
            "x": len(power_data),
            "y": calc_power()
        })
        
        update_power_display()

    # -------------------------
    # AUTOMATION LOGIC
    # -------------------------
    def apply_security_mode(mode):
        """Smart automation based on security mode"""
        nonlocal door_locked, light_on, thermostat_value, security_mode
        security_mode = mode
        
        if mode == "AWAY":
            door_locked = True
            light_on = False
            thermostat_value = 20  # Energy saving
            record("security", "system", f"Security mode: {mode}")
        elif mode == "SLEEP":
            door_locked = True
            light_on = False
            thermostat_value = 19  # Optimal sleep temp
            record("security", "system", f"Security mode: {mode}")
        elif mode == "HOME":
            door_locked = False
            thermostat_value = 22
            record("security", "system", f"Security mode: {mode}")
        
        # Update all UI elements
        refresh_all_status()
        page.update()

    def refresh_all_status():
        """Refresh all device status displays"""
        light_status.value = f"Status: {'ON' if light_on else 'OFF'}"
        door_status.value = f"Door: {'LOCKED' if door_locked else 'UNLOCKED'}"
        thermo_status.value = f"Set point: {thermostat_value} °C"
        fan_status.value = f"Fan speed: {fan_speed}"

    # -------------------------
    # DEVICE ACTIONS
    # -------------------------
    def toggle_light(e):
        nonlocal light_on
        light_on = not light_on
        record("light", "light1", "Turn ON" if light_on else "Turn OFF")

        light_status.value = f"Status: {'ON' if light_on else 'OFF'}"
        e.control.text = "Turn OFF" if light_on else "Turn ON"
        light_status.update()
        e.control.update()
        page.update()

    def toggle_door(e):
        nonlocal door_locked
        door_locked = not door_locked
        record("door", "door1", "Unlock" if not door_locked else "Lock")

        door_status.value = f"Door: {'LOCKED' if door_locked else 'UNLOCKED'}"
        e.control.text = "Unlock" if door_locked else "Lock"
        door_status.update()
        e.control.update()
        page.update()

    def change_temp(e):
        nonlocal thermostat_value
        thermostat_value = int(e.control.value)
        record("thermostat", "thermo1", f"Set {thermostat_value}°C")

        thermo_status.value = f"Set point: {thermostat_value} °C"
        thermo_status.update()
        page.update()

    def change_fan(e):
        nonlocal fan_speed
        fan_speed = int(e.control.value)
        record("fan", "fan1", f"Speed {fan_speed}")

        fan_status.value = f"Fan speed: {fan_speed}"
        fan_status.update()
        page.update()

    # -------------------------
    # EXPORT FUNCTIONALITY
    # -------------------------
    def export_data(e):
        """Export logs and analytics to JSON"""
        export_obj = {
            "export_time": datetime.now().isoformat(),
            "device_states": {
                "light": light_on,
                "door_locked": door_locked,
                "thermostat": thermostat_value,
                "fan_speed": fan_speed,
                "security_mode": security_mode
            },
            "action_log": action_log,
            "power_data": power_data,
            "analytics": {
                "total_actions": len(action_log),
                "current_power_w": calc_power(),
                "estimated_monthly_cost": calc_cost()
            }
        }
        
        # In a real app, this would save to file
        print(json.dumps(export_obj, indent=2))
        
        # Show confirmation snackbar
        page.snack_bar = ft.SnackBar(
            content=ft.Text("Data exported to console (check terminal)"),
            action="OK"
        )
        page.snack_bar.open = True
        page.update()

    # -------------------------
    # HEADER WITH NAVIGATION
    # -------------------------
    def header(active):
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("🏠 Smart Home IoT Dashboard", size=26, weight="bold"),
                ft.Row(
                    controls=[
                        ft.TextButton(
                            "Overview",
                            on_click=lambda e: page.go("/"),
                            style=ft.ButtonStyle(
                                color=ft.Colors.BLUE if active == "overview" else ft.Colors.BLACK
                            )
                        ),
                        ft.TextButton(
                            "Statistics",
                            on_click=lambda e: page.go("/stats"),
                            style=ft.ButtonStyle(
                                color=ft.Colors.BLUE if active == "stats" else ft.Colors.BLACK
                            )
                        ),
                        ft.TextButton(
                            "Automation",
                            on_click=lambda e: page.go("/automation"),
                            style=ft.ButtonStyle(
                                color=ft.Colors.BLUE if active == "automation" else ft.Colors.BLACK
                            )
                        )
                    ]
                )
            ]
        )

    # -------------------------
    # DETAILS PAGE TEMPLATE
    # -------------------------
    def detail_page(device_key, title, id, type, state):
        return ft.View(
            route=f"/details/{device_key}",
            controls=[
                ft.Text("🏠 Smart Home IoT Dashboard", size=26, weight="bold"),
                ft.Container(
                    width=700,
                    padding=20,
                    bgcolor=ft.Colors.GREY_100,
                    border_radius=10,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    content=ft.Column(
                        controls=[
                            ft.Text(f"{title} Details", size=22, weight="bold"),
                            ft.Divider(),
                            ft.Text(f"Device ID: {id}", size=14),
                            ft.Text(f"Type: {type}", size=14),
                            ft.Text(f"Current State: {state}", size=16, weight="bold", color=ft.Colors.BLUE),
                            ft.Container(height=10),
                            ft.Text("Recent Activity Log", size=18, weight="bold"),
                            ft.Container(
                                height=200,
                                bgcolor=ft.Colors.WHITE,
                                padding=10,
                                border_radius=5,
                                content=ft.Column(
                                    [ft.Text(t, size=12) for t in (device_logs[device_key][-10:] if device_logs[device_key] else ["No activity yet"])],
                                    scroll=ft.ScrollMode.AUTO
                                )
                            ),
                            ft.Container(height=10),
                            ft.TextButton("← Back to Overview", on_click=lambda e: page.go("/"))
                        ]
                    )
                )
            ]
        )

    # -------------------------
    # ROUTE HANDLER
    # -------------------------
    def route_change(route):
        page.views.clear()
        refresh_all_status()

        # -------------------- OVERVIEW -----------------------
        if page.route == "/":
            # Real-time power monitoring card
            power_card = ft.Container(
                width=280,
                height=160,
                bgcolor=ft.Colors.BLUE_GREY_900,
                padding=20,
                border_radius=12,
                content=ft.Column(
                    controls=[
                        ft.Text("⚡ Power Usage", size=16, color=ft.Colors.WHITE70),
                        power_consumption_text,
                        cost_estimate_text,
                        ft.Container(
                            padding=ft.padding.only(top=8),
                            content=ft.Text(
                                f"Mode: {security_mode}",
                                size=12,
                                color=ft.Colors.WHITE60
                            )
                        )
                    ]
                )
            )

            light_card = ft.Container(
                width=360, bgcolor="#FFEFC2", padding=15, border_radius=10,
                content=ft.Column(
                    controls=[
                        ft.Row([
                            ft.Icon(ft.Icons.LIGHTBULB, size=24),
                            ft.Text("Living Room Light", size=18, weight="bold")
                        ]),
                        light_status,
                        ft.Text("Smart LED bulb with energy monitoring"),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.TextButton("Details →", on_click=lambda e: page.go("/details/light")),
                                ft.FilledButton("Turn ON" if not light_on else "Turn OFF", on_click=toggle_light)
                            ]
                        )
                    ]
                )
            )

            door_card = ft.Container(
                width=360, bgcolor="#FBE2D0", padding=15, border_radius=10,
                content=ft.Column(
                    controls=[
                        ft.Row([
                            ft.Icon(ft.Icons.DOOR_FRONT_DOOR, size=24),
                            ft.Text("Front Door", size=18, weight="bold")
                        ]),
                        door_status,
                        ft.Text("Smart lock with remote access"),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.TextButton("Details →", on_click=lambda e: page.go("/details/door")),
                                ft.FilledButton("Unlock" if door_locked else "Lock", on_click=toggle_door)
                            ]
                        )
                    ]
                )
            )

            thermo_card = ft.Container(
                width=360, bgcolor="#FFD6E0", padding=15, border_radius=10,
                content=ft.Column(
                    controls=[
                        ft.Row([
                            ft.Icon(ft.Icons.THERMOSTAT, size=24),
                            ft.Text("Climate Control", size=18, weight="bold")
                        ]),
                        thermo_status,
                        ft.Text("Adjust temperature (15-30°C)"),
                        ft.Slider(min=15, max=30, value=thermostat_value, on_change=change_temp, label="{value}°C"),
                        ft.TextButton("Details →", on_click=lambda e: page.go("/details/thermostat"))
                    ]
                )
            )

            fan_card = ft.Container(
                width=360, bgcolor="#D6F5FF", padding=15, border_radius=10,
                content=ft.Column(
                    controls=[
                        ft.Row([
                            ft.Icon(ft.Icons.AIR, size=24),
                            ft.Text("Ceiling Fan", size=18, weight="bold")
                        ]),
                        fan_status,
                        ft.Text("Speed: 0 (OFF) → 3 (MAX)"),
                        ft.Slider(min=0, max=3, divisions=3, value=fan_speed, on_change=change_fan, label="{value}"),
                        ft.TextButton("Details →", on_click=lambda e: page.go("/details/fan"))
                    ]
                )
            )

            page.views.append(
                ft.View(
                    route="/",
                    controls=[
                        header("overview"),
                        ft.Container(height=10),
                        power_card,
                        ft.Container(height=10),
                        ft.Text("💡 Lighting & Security", size=20, weight="bold"),
                        ft.Row([light_card, door_card], spacing=20, alignment=ft.MainAxisAlignment.CENTER),
                        ft.Text("🌡️ Climate Control", size=20, weight="bold"),
                        ft.Row([thermo_card, fan_card], spacing=20, alignment=ft.MainAxisAlignment.CENTER)
                    ]
                )
            )

        # -------------------- STATISTICS -----------------------
        elif page.route == "/stats":
            if len(power_data) > 0:
                points = [ft.LineChartDataPoint(p["x"], p["y"]) for p in power_data]
                max_x = max((p["x"] for p in power_data), default=10)
                max_y = max((p["y"] for p in power_data), default=100)
            else:
                points = [ft.LineChartDataPoint(0, 0)]
                max_x = 10
                max_y = 100

            chart = ft.LineChart(
                data_series=[
                    ft.LineChartData(
                        points,
                        color=ft.Colors.BLUE,
                        stroke_width=3,
                        curved=True,
                        prevent_curve_over_shooting=True
                    )
                ],
                min_x=0, max_x=max_x, min_y=0, max_y=max_y,
                expand=True,
                border=ft.border.all(1, ft.Colors.GREY_400),
                horizontal_grid_lines=ft.ChartGridLines(interval=20, color=ft.Colors.GREY_300, width=1),
                vertical_grid_lines=ft.ChartGridLines(interval=5, color=ft.Colors.GREY_300, width=1),
            )

            # Analytics summary
            total_actions = len(action_log)
            avg_power = sum(p["y"] for p in power_data) / len(power_data) if power_data else 0
            
            analytics_row = ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.Container(
                        bgcolor=ft.Colors.BLUE_50,
                        padding=15,
                        border_radius=8,
                        content=ft.Column([
                            ft.Text("Total Actions", size=12, color=ft.Colors.BLUE_GREY),
                            ft.Text(str(total_actions), size=28, weight="bold")
                        ])
                    ),
                    ft.Container(
                        bgcolor=ft.Colors.GREEN_50,
                        padding=15,
                        border_radius=8,
                        content=ft.Column([
                            ft.Text("Avg Power", size=12, color=ft.Colors.BLUE_GREY),
                            ft.Text(f"{avg_power:.1f}W", size=28, weight="bold")
                        ])
                    ),
                    ft.Container(
                        bgcolor=ft.Colors.ORANGE_50,
                        padding=15,
                        border_radius=8,
                        content=ft.Column([
                            ft.Text("Current Draw", size=12, color=ft.Colors.BLUE_GREY),
                            ft.Text(f"{calc_power()}W", size=28, weight="bold")
                        ])
                    )
                ]
            )

            table = ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("Time", weight="bold")),
                    ft.DataColumn(ft.Text("Device", weight="bold")),
                    ft.DataColumn(ft.Text("Action", weight="bold")),
                    ft.DataColumn(ft.Text("Power (W)", weight="bold")),
                ],
                rows=[
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(log["time"])),
                            ft.DataCell(ft.Text(log["device"])),
                            ft.DataCell(ft.Text(log["action"])),
                            ft.DataCell(ft.Text(str(log.get("power", 0)))),
                        ]
                    )
                    for log in action_log[-15:]  # Last 15 actions
                ]
            )

            page.views.append(
                ft.View(
                    route="/stats",
                    controls=[
                        header("stats"),
                        ft.Container(height=10),
                        analytics_row,
                        ft.Container(height=15),
                        ft.Text("📊 Power Consumption Monitor", size=20, weight="bold"),
                        ft.Container(
                            height=280,
                            padding=10,
                            bgcolor=ft.Colors.WHITE,
                            content=chart,
                            border=ft.border.all(1, ft.Colors.GREY_300),
                            border_radius=8
                        ),
                        ft.Container(height=10),
                        ft.Row([
                            ft.Text("📋 Activity Log", size=20, weight="bold"),
                            ft.IconButton(
                                icon=ft.Icons.DOWNLOAD,
                                tooltip="Export data",
                                on_click=export_data
                            )
                        ]),
                        ft.Container(
                            padding=10,
                            bgcolor=ft.Colors.WHITE,
                            content=table,
                            border=ft.border.all(1, ft.Colors.GREY_300),
                            border_radius=8
                        )
                    ]
                )
            )

        # -------------------- AUTOMATION -----------------------
        elif page.route == "/automation":
            page.views.append(
                ft.View(
                    route="/automation",
                    controls=[
                        header("automation"),
                        ft.Container(height=10),
                        ft.Text("🤖 Smart Automation & Scenes", size=24, weight="bold"),
                        ft.Text("Configure automated behaviors based on security modes", size=14, color=ft.Colors.GREY_700),
                        ft.Container(height=20),
                        
                        ft.Container(
                            width=800,
                            bgcolor=ft.Colors.GREY_100,
                            padding=20,
                            border_radius=10,
                            content=ft.Column([
                                ft.Text("Security Modes", size=18, weight="bold"),
                                ft.Divider(),
                                
                                ft.Container(
                                    padding=15,
                                    bgcolor=ft.Colors.GREEN_50,
                                    border_radius=8,
                                    content=ft.Column([
                                        ft.Row([
                                            ft.Icon(ft.Icons.HOME, size=32, color=ft.Colors.GREEN),
                                            ft.Column([
                                                ft.Text("HOME Mode", size=16, weight="bold"),
                                                ft.Text("Comfortable settings, door unlocked", size=12)
                                            ])
                                        ]),
                                        ft.FilledButton(
                                            "Activate HOME",
                                            on_click=lambda e: apply_security_mode("HOME"),
                                            disabled=security_mode == "HOME"
                                        )
                                    ])
                                ),
                                
                                ft.Container(height=10),
                                
                                ft.Container(
                                    padding=15,
                                    bgcolor=ft.Colors.BLUE_50,
                                    border_radius=8,
                                    content=ft.Column([
                                        ft.Row([
                                            ft.Icon(ft.Icons.BEDTIME, size=32, color=ft.Colors.BLUE),
                                            ft.Column([
                                                ft.Text("SLEEP Mode", size=16, weight="bold"),
                                                ft.Text("All secured, optimal sleep temp (19°C)", size=12)
                                            ])
                                        ]),
                                        ft.FilledButton(
                                            "Activate SLEEP",
                                            on_click=lambda e: apply_security_mode("SLEEP"),
                                            disabled=security_mode == "SLEEP"
                                        )
                                    ])
                                ),
                                
                                ft.Container(height=10),
                                
                                ft.Container(
                                    padding=15,
                                    bgcolor=ft.Colors.ORANGE_50,
                                    border_radius=8,
                                    content=ft.Column([
                                        ft.Row([
                                            ft.Icon(ft.Icons.SHIELD, size=32, color=ft.Colors.ORANGE),
                                            ft.Column([
                                                ft.Text("AWAY Mode", size=16, weight="bold"),
                                                ft.Text("Maximum security, energy saving (20°C)", size=12)
                                            ])
                                        ]),
                                        ft.FilledButton(
                                            "Activate AWAY",
                                            on_click=lambda e: apply_security_mode("AWAY"),
                                            disabled=security_mode == "AWAY"
                                        )
                                    ])
                                ),
                                
                                ft.Container(height=20),
                                ft.Text(f"Current Mode: {security_mode}", size=16, weight="bold", color=ft.Colors.BLUE),
                            ])
                        )
                    ]
                )
            )

        # -------------------- DETAILS -----------------------
        elif page.route == "/details/light":
            page.views.append(detail_page("light", "Living Room Light", "light1", "Smart LED",
                                          "ON" if light_on else "OFF"))

        elif page.route == "/details/door":
            page.views.append(detail_page("door", "Front Door", "door1", "Smart Lock",
                                          "LOCKED" if door_locked else "UNLOCKED"))

        elif page.route == "/details/thermostat":
            page.views.append(detail_page("thermostat", "Thermostat", "thermo1", "Climate Control",
                                          f"{thermostat_value}°C"))

        elif page.route == "/details/fan":
            page.views.append(detail_page("fan", "Ceiling Fan", "fan1", "Smart Fan",
                                          f"Speed {fan_speed}"))

        page.update()

    # Initialize (router will build the page)
    page.on_route_change = route_change
    page.go("/")


ft.app(target=main)