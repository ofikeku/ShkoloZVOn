from data.сall_schedule import get_all_schedule, create_schedule, return_bells, delite_schedule, edit_schedule
from logic.timer import TimerMusic
from logic.music_player import MusicPlayer
from data.music import MusicHandler

import flet as ft


def main(page: ft.Page):
    page.window.width = 770
    page.window.height = 700
    page.title = 'ШколоZVOн'
    page.window.resizable = False

    global tim, edit_mod
    edit_mod = False

    timetable = ft.TextField(label='Название нового расписания')
    schedule_zvonkov = get_all_schedule()
    print(schedule_zvonkov)
    schedule = []

    bell_list = ft.Column(
        [
            ft.TextField(label='Название расписания'),
            ft.Button('Добавить звонок', on_click=lambda e: new_bell(e))
        ],
        spacing=15,
        width=450,
        height=450,
        scroll=ft.ScrollMode.AUTO
    )

    def close_dialog(e):
        page.close(dialog_window)

    dialog_window = ft.AlertDialog(
        title=ft.Text("Редактировать задание"),
        content=bell_list,
        actions=[
            ft.Button("Отмена", on_click=close_dialog),
            ft.Button("Сохранить", on_click=lambda e: new_timetable(e)),
        ],
    )

    def get_clicked(e):
        bell_list.controls = [timetable, ft.Button('Добавить звонок', on_click=new_bell)]
        dialog_window.open = True
        page.update()

    def new_bell(e):
        bell_list.controls.append(ft.TextField(label='Время', width=100))
        # Достаточно обновить только страницу, Flet обновит и диалог
        page.update()

    def click_schedule(e):
        for i in view_schedule.controls[0].controls:
            if i.data == e.control.data:
                i.content.controls[0].value = not i.content.controls[0].value
        page.update()
        global tim
        if i.content.controls[0].value:
            tim = TimerMusic(MusicPlayer().play_music, [MusicHandler().random_music(), 15],
                             list_time_music=return_bells(e.control.data))
            tim.start()
        else:
            tim.stop()

    def change(e):
        global tim
        if e.control.value:
            tim = TimerMusic(MusicPlayer().play_music, [MusicHandler().random_music(), 15],
                             list_time_music=return_bells(e.control.data))
            tim.start()
        else:
            tim.stop()

    def click_delete(e):
        delite_schedule(e.control.data)
        schedule_zvonkov.remove(e.control.data)
        main_column.controls = start()
        page.update()

    def click_edit(e):
        try:
            tim.stop()
        except NameError:
            pass
        global edit_mod
        edit_mod = True
        timetable.value = e.control.data
        list_edit = [timetable, ft.Button('Добавить звонок', on_click=new_bell)]  # не знаю как назвать
        for i in return_bells(e.control.data):
            list_edit.append(ft.TextField(label="Время", value=i))
        bell_list.controls = list_edit
        dialog_window.open = True
        page.update()

    def start():
        schedule.clear()  # Очищаем старый список перед пересборкой
        for i in schedule_zvonkov:
            schedule.append(ft.Container(
                ft.Row(
                    controls=[
                        ft.Checkbox(value=False, on_change=change, data=i),
                        # Используем e.control.data, который передаем при клике
                        ft.Text(spans=[ft.TextSpan(i, on_click=click_schedule, data=i)], size=20),
                        ft.Row(controls=[ft.IconButton(icon=ft.Icons.EDIT_SHARP, on_click=click_edit, data=i),
                                         ft.IconButton(icon=ft.Icons.DELETE, on_click=click_delete, data=i)], )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                width=400,
                alignment=ft.alignment.Alignment(0, 0),
                border_radius=24,
                padding=20,
                shadow=ft.BoxShadow(
                    spread_radius=1,
                    blur_radius=15,
                    color=ft.Colors.BLUE_GREY_300,
                    offset=ft.Offset(0, 0),
                    blur_style=ft.ShadowBlurStyle.OUTER),
                bgcolor="white",
                data=i
            ))
        return schedule

    def new_timetable(e):
        global edit_mod
        if timetable.value:
            list_bells = []
            for i in bell_list.controls[2:]:
                if i.value:
                    list_bells.append(i.value)

            if edit_mod:
                print("[eq")
                edit_schedule(timetable.value, list_bells)
                edit_mod = False
            else:
                print(1212121)
                schedule_zvonkov.append(timetable.value)
                create_schedule(timetable.value, list_bells)

        main_column.controls = start()

        page.close(dialog_window)
        timetable.value = ''
        page.update()

    main_column = ft.Column(controls=start(), height=page.window.height, )

    view_schedule = ft.Row(
        controls=[
            main_column,
            ft.Column(controls=[ft.CupertinoFilledButton("Создать новое расписание", on_click=get_clicked)], )],
        expand=True
    )

    layout = ft.Column(controls=[
        view_schedule,
        ft.Container(content=ft.Text('made by: ofikeku , uroka09'), padding=15, alignment=ft.alignment.center, )
    ], expand=True)

    page.add(dialog_window, layout)


ft.app(target=main)
