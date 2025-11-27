import flet as ft
import asyncio

async def work(page: ft.Page, status: ft.Text, pb: ft.ProgressBar):
    status.value = "Working..."
    pb.value = 0
    page.update()
    for i in range(10):
        await asyncio.sleep(0.2) # non-blocking wait
        pb.value = (i+1)/10
        page.update()

    status.value = "Done"
    page.update()

def main(page: ft.Page):
    page.title = "Async (non-blocking app)"
    status = ft.Text("Idle")
    pb = ft.ProgressBar(width=300, value=0)

    def on_click(_):
        #IMPORTANT => pass the coroutine FUNCTION + its args (no prantheses!)
        page.run_task(work, page, status, pb)


    page.add(ft.ElevatedButton("Start", on_click=on_click), pb, status)

ft.app(main)