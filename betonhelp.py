import flet as ft
from back import back_to_main

def main_web(e):
    import beton


    
def main(betomhelp: ft.Page):
    btnsign = ft.Button()
    betomhelp.title ="برنامه بدست اوردن مصالح ساختمان"
    betomhelp.padding = 20
    betomhelp.spacing = 15
    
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
        on_click=lambda  e: back_to_main(betomhelp),
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    lbl = ft.Text(
            "این برنامه برای بدست اوردن تقریبی مصالح ساختمان میباشد"
        )

    betomhelp.add(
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