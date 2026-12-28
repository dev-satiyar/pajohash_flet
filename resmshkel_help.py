import flet as ft
from back import back_to_main
from main import open_page
def main(page: ft.Page):
    def main_web(e):
        open_page(e, "resmshekl")

    def main(resm: ft.Page):
        btnsign = ft.Button()
        resm.title ="برنامه رسم شکل"
        resm.padding = 20
        resm.spacing = 15
        
        btnsign= ft.Button(
                content="برای اجرا برنامه  کلیک کنید",
                on_click=main_web,
                
                width=220
            )
        btn_back = ft.Button(
            content="برگشت به صفحه اصلی",
            icon=ft.Icons.HOME,
            bgcolor="red",
            color="white",
            on_click=lambda  e: back_to_main(page),
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12)
            )
        )
        lbl = ft.Text(
                "این برنامه برای ساخت شکل‌های متنوع با رنگ مختلف می‌باشد"
            )

        resm.add(
                ft.Column(
                    controls=[
                        ft.Row(
                            controls=[btnsign,btn_back],
                            alignment=ft.MainAxisAlignment.CENTER
                        ),
                        lbl
                    ]
                )
            )

    if __name__ == "__main__":
        ft.run(main)