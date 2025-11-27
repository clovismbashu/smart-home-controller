import flet as ft
from flet.security import encrypt, decrypt

def main(page: ft.Page):
    page.title = "🔐 Encrypted Chat App"
    page.vertical_alignment = ft.MainAxisAlignment.START

    # --- UI elements ---
    username = ft.TextField(label="Your Name", width=200)
    passphrase = ft.TextField(label="Passphrase", password=True, can_reveal_password=True, width=250)
    topic = ft.Dropdown(
        label="Select Topic",
        width=200,
        options=[
            ft.dropdown.Option("General"),
            ft.dropdown.Option("Work"),
            ft.dropdown.Option("Random"),
        ],
        value="General",
    )

    message_input = ft.TextField(hint_text="Type your message...", expand=True)
    send_button = ft.ElevatedButton("Send", icon=ft.Icons.SEND)
    messages_column = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)

    # --- Subscribe/unsubscribe ---
    subscribed_topics = set()

    def handle_incoming_message(topic_name, encrypted_data):
        """Handle received messages and decrypt them."""
        try:
            decrypted = decrypt(encrypted_data, passphrase.value)
            messages_column.controls.append(ft.Text(f"[{topic_name}] {decrypted}"))
        except Exception:
            messages_column.controls.append(
                ft.Text(f"[{topic_name}] ❌ Unable to decrypt message (wrong passphrase)", color=ft.colors.RED)
            )
        page.update()

    def subscribe_topic(e):
        selected = topic.value
        if selected not in subscribed_topics:
            page.pubsub.subscribe_topic(selected, handle_incoming_message)
            subscribed_topics.add(selected)
            messages_column.controls.append(ft.Text(f"✅ Subscribed to '{selected}'", color=ft.colors.BLUE))
            page.update()

    def unsubscribe_topic(e):
        selected = topic.value
        if selected in subscribed_topics:
            page.pubsub.unsubscribe_topic(selected)
            subscribed_topics.remove(selected)
            messages_column.controls.append(ft.Text(f"🚫 Unsubscribed from '{selected}'", color=ft.colors.GREY))
            page.update()

    def send_message(e):
        """Encrypt and send a message to the selected topic."""
        if not username.value or not passphrase.value or not message_input.value:
            page.snack_bar = ft.SnackBar(ft.Text("Please enter your name, passphrase, and message."))
            page.snack_bar.open = True
            page.update()
            return

        try:
            plain_text = f"{username.value}: {message_input.value}"
            encrypted_text = encrypt(plain_text, passphrase.value)
            page.pubsub.send_all_on_topic(topic.value, encrypted_text)
            message_input.value = ""
            page.update()
        except Exception as err:
            messages_column.controls.append(ft.Text(f"Error encrypting message: {err}", color=ft.colors.RED))
            page.update()

    def on_close(e):
        page.pubsub.unsubscribe_all()

    page.on_close = on_close
    send_button.on_click = send_message

    # --- Layout ---
    page.add(
        ft.Column(
            [
                ft.Row([username, passphrase, topic], alignment=ft.MainAxisAlignment.START),
                ft.Row(
                    [
                        ft.ElevatedButton("Subscribe", on_click=subscribe_topic, icon=ft.Icons.ADD),
                        ft.ElevatedButton("Unsubscribe", on_click=unsubscribe_topic, icon=ft.Icons.REMOVE),
                    ],
                    spacing=10,
                ),
                ft.Row([message_input, send_button]),
                ft.Container(ft.Text("Messages:"), padding=5),
                ft.Container(messages_column, expand=True, bgcolor="#F9F9F9", padding=10, border_radius=10),
            ],
            expand=True,
            spacing=10,
        )
    )

ft.app(target=main, view=ft.WEB_BROWSER)
