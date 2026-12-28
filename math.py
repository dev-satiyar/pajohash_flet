# " این برنامه برای بدست اوردن محیط و مساحت شکل های دایره , مربع و مستطیل میباشد"
import flet as ft

def circl(e):
    import Circl
def square(e):
    import square
def rectangel(e):
    import shapRectangle   
def back_button(e):
    import main
    main.show_home(e.page) 
def main(number: ft.Page):
    btnsign = ft.Button()
    number.title ="برنامه بدست اوردن محیط و مساحت شکل ها مختلف"
    number.padding = 20
    number.spacing = 15
    
    btncircl= ft.Button(
            content="دایره",
            on_click=circl,
            width=220
        )
    
    btnsquare= ft.Button(
                content="مربع",
                on_click=square,
                width=220
            )
    btnrectangel= ft.Button(
                    content="مستطیل",
                    on_click=rectangel,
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
            " این برنامه برای بدست اوردن محیط و مساحت شکل های دایره , مربع و مستطیل میباشد"
        )

    number.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btncircl,btnrectangel,btnsquare,btn_back],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)
