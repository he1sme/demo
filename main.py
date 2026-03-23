import base64
import os
import tkinter as tk
from tkinter import StringVar, Tk, messagebox, ttk
from typing import Optional

from database import InitDatabase, LookupExplorer, ProductsExplorer, UsersExplorer
from models import ProductsView, UserView


class ProductForm(tk.Toplevel):
    def __init__(self, master, title: str, fields: dict, submit_text: str, on_submit, on_delete=None, read_only_article=False):
        super().__init__(master)
        self.title(title)
        self.geometry('820x680')
        self.resizable(False, False)
        self.configure(bg='#ffffff')
        self.on_submit = on_submit
        self.values = fields
        self.inputs = {}
        self.grab_set()

        icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets2', 'Icon.ico')
        try:
            self.iconbitmap(icon_path)
        except Exception:
            pass

        container = tk.Frame(self, bg='#ffffff', padx=36, pady=28)
        container.pack(fill='both', expand=True)

        if on_delete:
            delete_btn = ttk.Button(container, text='Удалить продукт', command=on_delete, style='Neutral.TButton')
            delete_btn.grid(row=0, column=2, sticky='e', padx=(20, 0), pady=(0, 8))

        rows = [
            ('Артикль (уникальный)', 'article', 'entry'),
            ('Имя', 'name', 'entry'),
            ('Цена', 'price', 'entry'),
            ('Скидка', 'discount', 'entry'),
            ('Описание', 'description', 'entry'),
            ('Категория', 'category', 'combo'),
            ('Издатель', 'producer', 'combo'),
            ('Создатель', 'creator', 'combo'),
            ('Единицы измерения', 'unit', 'combo'),
        ]

        if 'count' in fields:
            rows.append(('Количество', 'count', 'entry'))
        if 'photo' in fields:
            rows.append(('Изображение', 'photo', 'entry'))

        for index, (label, key, widget_type) in enumerate(rows):
            tk.Label(
                container,
                text=label,
                bg='#ffffff',
                font=('Times New Roman', 16, 'italic'),
                anchor='w',
            ).grid(row=index + 1, column=0, sticky='w', pady=12, padx=(0, 20))

            if widget_type == 'combo':
                widget = ttk.Combobox(container, state='readonly', width=28)
                widget['values'] = fields[f'{key}_options']
                widget.set(fields[key])
            else:
                widget = ttk.Entry(container, width=30)
                widget.insert(0, str(fields[key]))
                if read_only_article and key == 'article':
                    widget.configure(state='readonly')
            widget.grid(row=index + 1, column=1, sticky='w', pady=12)
            self.inputs[key] = widget

        actions_row = len(rows) + 2
        actions_frame = tk.Frame(container, bg='#ffffff')
        actions_frame.grid(row=actions_row, column=1, sticky='e', pady=(28, 0))
        submit_btn = ttk.Button(actions_frame, text=submit_text, command=self.submit, style='Accent.TButton')
        submit_btn.pack(anchor='e')

    def submit(self):
        data = {}
        for key, widget in self.inputs.items():
            if isinstance(widget, ttk.Combobox):
                data[key] = widget.get().strip()
            else:
                state = str(widget.cget('state'))
                if state == 'readonly':
                    data[key] = self.values[key]
                else:
                    data[key] = widget.get().strip()
        self.on_submit(data)


class App:
    def __init__(self, app: Tk):
        InitDatabase()
        self.root = app
        self.root.title('ПА-БУ Демо экзамен П2-22 Перетятько')
        self.root.geometry('1200x800')
        self.root.configure(bg='#ffffff')
        self.images = []

        icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets2', 'Icon.ico')
        try:
            self.root.iconbitmap(icon_path)
        except Exception:
            pass

        self.main_frame = ttk.Frame(self.root, padding='5')
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.current_logged_user: Optional[UserView] = None
        self.current_filter = 'Все'
        self.current_sort = 'По умолчанию'
        self.current_search = ''

        self.setup_styles()
        self.load_reference_data()
        self.load_data()
        self.show_login_page()

    def setup_styles(self):
        styles = ttk.Style()
        styles.theme_use('alt')
        styles.configure('TFrame', background='#f5f7fb')
        styles.configure('TLabel', background='#f5f7fb')
        styles.configure('TCombobox', fieldbackground='#ffffff', background='#dfe6f1')
        styles.configure('Title.TLabel', font=('Times New Roman', 16, 'bold'))
        styles.configure('Normal.TLabel', font=('Times New Roman', 12))
        styles.configure('Small.TLabel', font=('Times New Roman', 10), background='#f5f7fb')
        styles.configure('CardTitle.TLabel', font=('Times New Roman', 10, 'bold'), background='#f5f7fb')
        styles.configure('Accent.TButton', background='#3d5a80', foreground='#ffffff', font=('Times New Roman', 12), borderwidth=0)
        styles.map('Accent.TButton', background=[('active', '#324a6b'), ('pressed', '#324a6b')], foreground=[('active', '#ffffff'), ('pressed', '#ffffff')])
        styles.configure('Neutral.TButton', background='#dbe4ee', foreground='#122033', font=('Times New Roman', 12), borderwidth=1)
        styles.map('Neutral.TButton', background=[('active', '#c7d5e3'), ('pressed', '#c7d5e3')], foreground=[('active', '#122033'), ('pressed', '#122033')])
        styles.configure('Dashed.TLabel', foreground='red', font=('Times New Roman', 10, 'overstrike'), background='#ffffff')
        styles.configure('Blue.TLabel', foreground='#2471B1', font=('Times New Roman', 10), background='#ffffff')
        styles.configure('GreenDiscount.TLabel', background='#2e8b57', foreground='#000000', font=('Times New Roman', 10))

    def load_reference_data(self):
        explorer = LookupExplorer()
        self.categories = [item.name for item in explorer.get_categories()]
        self.producers = [item.name for item in explorer.get_producers()]
        self.creators = [item.name for item in explorer.get_creators()]
        self.units = [item.name for item in explorer.get_units()]
        explorer.close()

    def load_data(self):
        users_explorer = UsersExplorer()
        self.all_logged_users = users_explorer.get_all_users()
        users_explorer.close()
        self.refresh_products()

    def refresh_products(self):
        products_explorer = ProductsExplorer()
        if self.current_filter == 'Все':
            products = products_explorer.get_all_products()
        else:
            products = products_explorer.get_products_by_producer(self.current_filter)
        products_explorer.close()
        products = self.apply_search(products)
        self.all_products = self.apply_sort(products)

    def apply_search(self, products: list[ProductsView]):
        query = self.current_search.strip().lower()
        if not query:
            return products
        return [
            item for item in products
            if query in ' '.join([
                item.article,
                item.name,
                item.category,
                item.producer,
                item.creator,
                item.description,
            ]).lower()
        ]

    def apply_sort(self, products: list[ProductsView]):
        if self.current_sort == 'Цена по возрастанию':
            return sorted(products, key=lambda item: item.price)
        if self.current_sort == 'Цена по убыванию':
            return sorted(products, key=lambda item: item.price, reverse=True)
        if self.current_sort == 'Скидка по возрастанию':
            return sorted(products, key=lambda item: item.discount)
        if self.current_sort == 'Скидка по убыванию':
            return sorted(products, key=lambda item: item.discount, reverse=True)
        return products

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def can_manage_products(self):
        return self.current_logged_user and self.current_logged_user.role in {'Администратор', 'Менеджер'}

    def show_login_page(self):
        self.clear_main_frame()
        self.current_logged_user = None

        login_frame = tk.Frame(self.main_frame, borderwidth=1, width=400, height=300, relief='solid', background='#ffffff')
        login_frame.pack_propagate(False)
        login_frame.pack(anchor=tk.CENTER, pady=220)

        ttk.Label(login_frame, text='Аутентификация', style='Title.TLabel').pack(pady=30)

        self.login_var = tk.StringVar()
        self.password_var = tk.StringVar()
        ttk.Entry(login_frame, textvariable=self.login_var, width=32).pack(pady=10)
        ttk.Entry(login_frame, textvariable=self.password_var, show='*', width=32).pack(pady=15)
        ttk.Button(login_frame, style='Accent.TButton', command=self.login_btn, text='Войти').pack(pady=10)

    def login_btn(self):
        login = self.login_var.get().strip()
        password = self.password_var.get().strip()
        for user in self.all_logged_users:
            if user.login == login and user.password == password:
                self.current_logged_user = user
                self.show_main_page()
                return
        messagebox.showerror('Ошибка входа', 'Неверный логин или пароль')

    def show_main_page(self):
        self.clear_main_frame()
        self.refresh_products()
        self.images = []

        top_bar = tk.Frame(self.main_frame, bg='#3d5a80', height=36)
        top_bar.pack(fill='x')
        top_bar.pack_propagate(False)

        icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets2', 'Icon.png')
        try:
            icon_image = self.load_png(icon_path)
            self.images.append(icon_image)
            tk.Label(top_bar, image=icon_image, bg='#3d5a80').pack(side='left', padx=(8, 6))
        except Exception:
            pass

        tk.Label(top_bar, text='ПА-БУ Демо экзамен П2-22 Перетятько', bg='#3d5a80', fg='#ffffff', font=('Segoe UI', 11, 'bold')).pack(side='left')

        filters_frame = ttk.Frame(self.main_frame)
        filters_frame.pack(fill='x', padx=6, pady=(6, 0))

        self.producers_combo_var = StringVar(value=self.current_filter)
        self.producers_combo = ttk.Combobox(filters_frame, textvariable=self.producers_combo_var, state='readonly', width=30)
        self.producers_combo['values'] = ['Все', *self.producers]
        self.producers_combo.pack(side='left', padx=(0, 8))
        self.producers_combo.bind('<<ComboboxSelected>>', self.prod_filters_change)

        self.search_var = StringVar(value=self.current_search)
        self.search_entry = ttk.Entry(filters_frame, textvariable=self.search_var, width=34)
        self.search_entry.pack(side='left', padx=(0, 8))
        self.search_entry.bind('<KeyRelease>', self.search_change)

        self.sort_combo_var = StringVar(value=self.current_sort)
        self.sort_combo = ttk.Combobox(filters_frame, textvariable=self.sort_combo_var, state='readonly', width=30)
        self.sort_combo['values'] = ['По умолчанию', 'Цена по возрастанию', 'Цена по убыванию', 'Скидка по возрастанию', 'Скидка по убыванию']
        self.sort_combo.pack(side='left')
        self.sort_combo.bind('<<ComboboxSelected>>', self.sort_change)

        ttk.Label(filters_frame, text=self.current_logged_user.fio, style='Normal.TLabel').pack(side='right', padx=(10, 0))

        content_frame = ttk.Frame(self.main_frame)
        content_frame.pack(fill='both', expand=True, padx=6, pady=6)

        canvas = tk.Canvas(content_frame, bg='#ffffff', highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient='vertical', command=canvas.yview)
        list_frame = ttk.Frame(canvas)
        list_frame.bind('<Configure>', lambda event: canvas.configure(scrollregion=canvas.bbox('all')))
        window_id = canvas.create_window((0, 0), window=list_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='left', fill='y')

        side_panel = ttk.Frame(content_frame, width=170)
        side_panel.pack(side='right', fill='y', padx=(12, 0))
        side_panel.pack_propagate(False)

        if self.can_manage_products():
            tk.Frame(side_panel, height=380, bg='#ffffff').pack(fill='x')
            ttk.Button(side_panel, text='Добавить Товар', style='Neutral.TButton', command=self.open_add_product_window).pack(anchor='center')

        ttk.Button(side_panel, text='Выход', style='Accent.TButton', command=self.show_login_page).pack(side='bottom', pady=10)

        for product in self.all_products:
            card_container = ttk.Frame(list_frame)
            card_container.pack(fill='x', pady=10)
            card = self.create_product_card(card_container, product)
            card.pack(fill='x', expand=True)

        def configure_canvas(event):
            canvas.itemconfigure(window_id, width=event.width)

        canvas.bind('<Configure>', configure_canvas)
        canvas.bind_all('<MouseWheel>', lambda event: canvas.yview_scroll(int(-event.delta / 120), 'units'))

    def prod_filters_change(self, _event=None):
        self.current_filter = self.producers_combo_var.get()
        self.show_main_page()

    def sort_change(self, _event=None):
        self.current_sort = self.sort_combo_var.get()
        self.show_main_page()

    def search_change(self, _event=None):
        self.current_search = self.search_var.get()
        self.show_main_page()

    def load_png(self, path) -> tk.PhotoImage:
        try:
            with open(path, 'rb') as file:
                image_data = file.read()
            b64_data = base64.b64encode(image_data).decode('utf-8')
            return tk.PhotoImage(data=b64_data)
        except Exception:
            fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets2', 'picture.png')
            return tk.PhotoImage(file=fallback)

    def create_product_card(self, parent: ttk.Frame, product: ProductsView) -> ttk.Frame:
        card = tk.Frame(parent, bg='#ffffff', borderwidth=2, relief='solid', padx=10, pady=10, highlightbackground='#c7d5e3', highlightthickness=1)

        photo_frame = tk.Frame(card, width=150, height=150, bg='#eef3f8', borderwidth=1, relief='solid')
        photo_frame.pack(side='left')
        photo_frame.pack_propagate(False)

        image_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets2', product.photo_url.strip() or 'picture.png')
        image = self.load_png(image_file)
        self.images.append(image)
        tk.Label(photo_frame, image=image, width=120, height=120, bg='#eef3f8').pack(expand=True)

        info_frame = tk.Frame(card, width=520, height=150, background='#ffffff', borderwidth=2, relief='solid')
        info_frame.pack(side='left', padx=8)
        info_frame.pack_propagate(False)

        tk.Label(info_frame, text=f'{product.category} | {product.name}', bg='#ffffff', font=('Times New Roman', 10, 'bold'), anchor='w').pack(fill='x', pady=1)
        tk.Label(info_frame, text=f'Описание товара: {product.description}', bg='#ffffff', font=('Times New Roman', 10), anchor='w').pack(fill='x', pady=1)
        tk.Label(info_frame, text=f'Производитель: {product.creator}', bg='#ffffff', font=('Times New Roman', 10), anchor='w').pack(fill='x', pady=1)
        tk.Label(info_frame, text=f'Поставщик: {product.producer}', bg='#ffffff', font=('Times New Roman', 10), anchor='w').pack(fill='x', pady=1)

        price_frame = tk.Frame(info_frame, bg='#ffffff')
        price_frame.pack(anchor='w', pady=1, fill='x')
        tk.Label(price_frame, text='Цена:', bg='#ffffff', font=('Times New Roman', 10)).pack(side='left')
        price_style = {'fg': 'red', 'font': ('Times New Roman', 10, 'overstrike')} if product.discount else {'fg': '#000000', 'font': ('Times New Roman', 10)}
        tk.Label(price_frame, text=f'{product.price}', bg='#ffffff', **price_style).pack(side='left', padx=(4, 4))
        if product.discount:
            discounted = product.price - product.price * product.discount / 100
            tk.Label(price_frame, text=f'{discounted}', bg='#ffffff', font=('Times New Roman', 10)).pack(side='left')

        tk.Label(info_frame, text=f'Единица измерения: {product.unit}', bg='#ffffff', font=('Times New Roman', 10), anchor='w').pack(fill='x', pady=1)
        count_fg = '#2471B1' if product.count == 0 else '#000000'
        tk.Label(info_frame, text=f'Количество на складе: {product.count}', fg=count_fg, bg='#ffffff', font=('Times New Roman', 10), anchor='w').pack(fill='x', pady=1)

        discount_frame = tk.Frame(card, width=100, height=150, borderwidth=1, relief='solid', bg='#2e8b57' if product.discount >= 15 else '#ffffff')
        discount_frame.pack(side='left')
        discount_frame.pack_propagate(False)
        tk.Label(discount_frame, text=f'{product.discount}', bg=discount_frame['bg'], font=('Times New Roman', 14), fg='#000000').pack(expand=True)

        if self.can_manage_products():
            clickable_widgets = [card, photo_frame, info_frame, discount_frame]
            for widget in clickable_widgets:
                widget.bind('<Button-1>', lambda _event, item=product: self.open_edit_product_window(item))
            for child in info_frame.winfo_children():
                child.bind('<Button-1>', lambda _event, item=product: self.open_edit_product_window(item))
            for child in photo_frame.winfo_children():
                child.bind('<Button-1>', lambda _event, item=product: self.open_edit_product_window(item))
            for child in discount_frame.winfo_children():
                child.bind('<Button-1>', lambda _event, item=product: self.open_edit_product_window(item))

        return card

    def open_add_product_window(self):
        fields = {
            'article': '',
            'name': '',
            'price': '',
            'discount': '',
            'description': '',
            'category': self.categories[0],
            'category_options': self.categories,
            'producer': self.producers[0],
            'producer_options': self.producers,
            'creator': self.creators[0],
            'creator_options': self.creators,
            'unit': self.units[0],
            'unit_options': self.units,
            'count': '',
        }

        def submit(data):
            try:
                self.validate_product_data(data, require_count=True)
                explorer = ProductsExplorer()
                explorer.add_product(
                    article=data['article'],
                    name=data['name'],
                    price=int(data['price']),
                    discount=int(data['discount']),
                    description=data['description'],
                    category_name=data['category'],
                    producer_name=data['producer'],
                    creator_name=data['creator'],
                    unit_name=data['unit'],
                    count=int(data['count']),
                    photo='picture.png',
                )
                explorer.close()
                form.destroy()
                self.show_main_page()
            except Exception as error:
                messagebox.showerror('Ошибка', str(error), parent=form)

        form = ProductForm(self.root, 'Добавление продукта', fields, 'Добавить', submit)

    def open_edit_product_window(self, product: ProductsView):
        fields = {
            'article': product.article,
            'name': product.name,
            'price': product.price,
            'discount': product.discount,
            'description': product.description,
            'category': product.category,
            'category_options': self.categories,
            'producer': product.producer,
            'producer_options': self.producers,
            'creator': product.creator,
            'creator_options': self.creators,
            'unit': product.unit,
            'unit_options': self.units,
            'photo': product.photo_url or 'picture.png',
        }

        def submit(data):
            try:
                self.validate_product_data(data, require_count=False)
                explorer = ProductsExplorer()
                explorer.update_product(
                    article=product.article,
                    name=data['name'],
                    price=int(data['price']),
                    discount=int(data['discount']),
                    description=data['description'],
                    category_name=data['category'],
                    producer_name=data['producer'],
                    creator_name=data['creator'],
                    unit_name=data['unit'],
                    photo=data['photo'] or 'picture.png',
                )
                explorer.close()
                form.destroy()
                self.show_main_page()
            except Exception as error:
                messagebox.showerror('Ошибка', str(error), parent=form)

        def delete_product():
            if not messagebox.askyesno('Подтверждение', 'Удалить продукт?', parent=form):
                return
            explorer = ProductsExplorer()
            explorer.delete_product(product.article)
            explorer.close()
            form.destroy()
            self.show_main_page()

        form = ProductForm(self.root, f'Изменение продукта {product.name}', fields, 'Изменить', submit, on_delete=delete_product, read_only_article=True)

    def validate_product_data(self, data: dict, require_count: bool):
        required_fields = ['article', 'name', 'price', 'discount', 'description', 'category', 'producer', 'creator', 'unit']
        if require_count:
            required_fields.append('count')

        for field in required_fields:
            if str(data.get(field, '')).strip() == '':
                raise ValueError('Заполните все поля')

        try:
            price = int(data['price'])
            discount = int(data['discount'])
            if require_count:
                count = int(data['count'])
            else:
                count = 0
        except ValueError:
            raise ValueError('Цена, скидка и количество должны быть целыми числами')

        if price < 0 or discount < 0 or discount > 100 or count < 0:
            raise ValueError('Проверьте числовые значения полей')

        if len(data['article']) > 20:
            raise ValueError('Артикль должен быть не длиннее 20 символов')


if __name__ == '__main__':
    root = Tk()
    App(root)
    root.mainloop()
