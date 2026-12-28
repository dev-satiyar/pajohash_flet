import flet as ft
from back import back_to_main
    
def main(page: ft.Page):

    txt_radius = ft.TextField(
        label=" ضلع را وارد نمایید", hint_text="ضلع به عدد"
    )

    result = ft.TextField(label='نتیجه برابر است با :',read_only=True)

    def area(e):
        heathe= float(txt_radius.value)
        area1=heathe*heathe
        result.value = f"نتیجه برابر است با :{area1}"
        page.update()

    def perimeter(e):
        heathe= float(txt_radius.value)
        
        perimeter1 = 4 * heathe

        result.value = f"نتیجه برابر است با : {perimeter1}"
        page.update()

    btnarea = ft.Button(
        content="مساحت",
        on_click=area
    )
    
    btnperimeter=ft.Button(
        content="محیط",
        on_click=perimeter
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
    

    page.add(
        txt_radius,
        result,
        ft.Column(
            controls=[
                ft.Row(
                    controls=[btnarea, btnperimeter,btn_back],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ]
        )
    )

ft.run(main)