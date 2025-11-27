import flet as ft
import asyncio
from datetime import datetime

async def ticker(page: ft.Page, log: ft.ListView, status: ft.Text):
    while True:

        #add current time to the  list
        log.controls.append(ft.Text(datetime.now().strftime("%H:%M:%S")))
        #update status
        status.value = f"Messages{len(log.controls)}"
        #update page
        page.update()
        #wait 1 second
        await asyncio.sleep(1)

def main(page: ft.Page):
    page.tittle = "Async Ticker"
    log = ft.ListView(height=200, auto_scroll=True)
    status = ft.Text("Idle")
    start_btn = ft.ElevatedButton("Start")
    stop_btn = ft.ElevatedButton("Stop", disabled=True)
    current_task = {"t": None} #tiny holder

    #Start and Stop Logic:
    def on_start(_):
       if current_task["t"] and not current_task["t"].done():
           return 
       log.controls.clear()
       status.value = "Running..."
       start_btn.disabled, stop_btn.disabled = True, False
       page.update()
       current_task["t"] = page.run_task(ticker, page, log, status)
       
    def on_stop(_):
       t = current_task["t"]
       if t and not t.done():
          t.cancel()
       status.value = "Stopped"
       start_btn.disabled, stop_btn.disabled = False, True
       page.update()

    start_btn.on_click = on_start
    stop_btn.on_click = on_stop
    
            
        

       