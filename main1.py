import flet as ft

def main(page: ft.Page):
    page.title = "Счётчик"
    
    count = 0

    text_hello = ft.Text(value="Нажато: 0 раз", size=20)

    def button_click(e):
        nonlocal count
        count += 1
        text_hello.value = f"Нажато: {count} раз"
        page.update()

    button = ft.ElevatedButton(
        content=ft.Text("Нажми меня"), 
        on_click=button_click
    )

    page.add(text_hello, button)

ft.app(target=main)