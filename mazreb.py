import flet as ft

def main_web(e):
    import help.mazrab2number
    
def main_web1(e):
    import help.mazrab3number
    
def back_button(e):
    import main
    main.show_home(e.page)

def main(number: ft.Page):
    btnsign2 = ft.Button()
    btnsign3 = ft.Button()
    number.title ="برنامه عدد تصادفی"
    number.padding = 20
    number.spacing = 15
    
    btnsign2= ft.Button(
            content="مضرب دو رقمی ",
            on_click=main_web,
            width=220
        )
    
    btnsign3= ft.Button(
                content="مضرب  سه رقمی ",
                on_click=main_web1,
                width=220
            )
    btn_back = ft.Button(
        content="برگشت به صفحه اصلی",
        icon=ft.Icons.HOME,
        bgcolor="red",
        color="white",
        on_click=back_button,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    lbl = ft.Text(
            "این برنامه برای بدست اوردن مضرب میباشد"
        )

    number.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btnsign2 , btnsign3,btn_back],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)