# Автор: Архипкина Виктория Михайловна, группа 1131

class StudentModel:
    def __init__(self):
        self.items = [
            {'id': 1, 'name': 'Молоко', 'price': 89},
            {'id': 2, 'name': 'Хлеб', 'price': 45},
            {'id': 3, 'name': 'Сыр', 'price': 210},
        ]

    def get_all(self):
        return self.items

    def get_by_id(self, item_id):
        for item in self.items:
            if item['id'] == item_id:
                return item
        return None


class StudentView:
    def show_list(self, items):
        print('Список товаров:')
        for item in items:
            print(f"{item['id']}. {item['name']} - {item['price']} руб.")

    def show_one(self, item):
        if item is None:
            print('Товар не найден')
        else:
            print('Выбранный товар:')
            print(f"Название: {item['name']}")
            print(f"Цена: {item['price']} руб.")


class StudentController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        data = self.model.get_all()
        self.view.show_list(data)
        print('-' * 30)
        item = self.model.get_by_id(2)
        self.view.show_one(item)


if __name__ == '__main__':
    model = StudentModel()
    view = StudentView()
    controller = StudentController(model, view)
    controller.run()
