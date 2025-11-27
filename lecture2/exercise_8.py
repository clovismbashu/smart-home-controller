import flet as ft


def main(page: ft.Page):
    page.title = "Daily Expenses Tracker"
    page.padding = 20
    page.theme_mode = ft.ThemeMode.LIGHT

    # Categories
    categories = ["Food", "Transport", "Bills", "Others"]
    expenses = {cat: 0 for cat in categories}

    # Table rows
    table_rows = []

    # Pie chart sections
    def get_pie_sections():
        total = sum(expenses.values())
        if total == 0:
            return []
        return [
            ft.PieChartSection(
                value=expenses[cat],
                title=f"{cat} ({expenses[cat]})",
                title_style=ft.TextStyle(size=12),
            ) for cat in categories if expenses[cat] > 0
        ]

    pie_chart = ft.PieChart(sections=get_pie_sections(), expand=True)

    # DataTable
    data_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Category")),
            ft.DataColumn(ft.Text("Description")),
            ft.DataColumn(ft.Text("Amount (€)")),
        ],
        rows=table_rows,
    )

    # Inputs
    category_field = ft.Dropdown(
        label="Category",
        options=[ft.dropdown.Option(cat) for cat in categories],
        width=200,
    )

    description_field = ft.TextField(hint_text="Description", width=200)
    amount_field = ft.TextField(hint_text="Amount", width=150, keyboard_type=ft.KeyboardType.NUMBER)

    def add_expense(e):
        cat = category_field.value
        desc = description_field.value
        try:
            amount = float(amount_field.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Please enter a valid amount"))
            page.snack_bar.open = True
            page.update()
            return

        if not cat or cat not in categories:
            page.snack_bar = ft.SnackBar(ft.Text("Select a valid category"))
            page.snack_bar.open = True
            page.update()
            return

        # Update expense summary
        expenses[cat] += amount

        # Add row to table
        row = ft.DataRow(cells=[
            ft.DataCell(ft.Text(cat)),
            ft.DataCell(ft.Text(desc)),
            ft.DataCell(ft.Text(str(amount))),
        ])
        data_table.rows.append(row)

        # Refresh pie chart
        pie_chart.sections = get_pie_sections()

        # Clear inputs
        description_field.value = ""
        amount_field.value = ""

        page.update()

    add_button = ft.ElevatedButton(text="Add Expense", on_click=add_expense)

    form = ft.Row([
        category_field,
        description_field,
        amount_field,
        add_button
    ], spacing=10)

    page.add(
        ft.Text("Daily Expense Manager", size=22, weight=ft.FontWeight.BOLD),
        form,
        ft.Container(height=20),
        ft.Text("Expenses Table", size=18, weight=ft.FontWeight.BOLD),
        data_table,
        ft.Container(height=20),
        ft.Text("Expense Distribution", size=18, weight=ft.FontWeight.BOLD),
        pie_chart
    )


ft.app(target=main)