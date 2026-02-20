import flet as ft
from db import main_db as db

def main(page: ft.Page):
    page.title = "test 2"
    

    db.init_db()

    tasks_column = ft.Column()
    task_input = ft.TextField(label="Новая задача")

    def load_tasks():
        tasks_column.controls.clear()
        tasks = db.get_tasks()

        for task in tasks:
            task_id, title, completed = task
            tasks_column.controls.append(
                create_task_row(task_id, title, completed)
            )

        page.update()

    def create_task_row(task_id, title, completed):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_task(task_id, e.control.value)
        )

        text = ft.Text(
            value=title,
            color="green" if completed else "black"
        )

        edit_btn = ft.IconButton(
            icon=ft.Icons.EDIT,
            on_click=lambda e: edit_task(task_id, text)
        )

        delete_btn = ft.IconButton(
            icon=ft.Icons.DELETE,
            on_click=lambda e: delete_task(task_id)
        )

        return ft.Row([checkbox, text, edit_btn, delete_btn])

    
    def add_task(e):
        if task_input.value:
            db.add_task(task_input.value)
            task_input.value = ""
            load_tasks()

    def delete_task(task_id):
        db.delete_task(task_id)
        load_tasks()


    def toggle_task(task_id, completed):
        db.toggle_task(task_id, int(completed))
        load_tasks()

    def edit_task(task_id, text_control):
        def save_edit(e):
            db.update_task(task_id, edit_field.value)
            page.dialog.open = False
            load_tasks()

        edit_field = ft.TextField(value=text_control.value)

        page.dialog = ft.AlertDialog(
            title=ft.Text("Редактировать задачу"),
            content=edit_field,
            actions=[
                ft.TextButton("Сохранить", on_click=save_edit)
            ]
        )

        page.dialog.open = True
        page.update()

    page.add(
        ft.Row([task_input, ft.Button("Добавить", on_click=add_task)]),
        tasks_column
    )

    load_tasks()

ft.run(main)