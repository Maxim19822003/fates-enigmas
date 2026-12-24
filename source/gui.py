import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import random
from database import CardDatabase

class TarotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fate's Enigmas - Раскладики на Таро")
        self.card_database = CardDatabase()  # Инициализация симулированной базы данных карт

        # Настройки стиля для кнопок
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TButton", 
                       padding=10,     
                       relief='flat',  
                       font=("Arial", 18),  
                       width=20,       
                       anchor="center")  
        
        # Дополнительные стили для активных кнопок
        style.map("TButton",
                 foreground=[('active', '#ffffff'), ('!disabled', '#ffffff')],  # Белые буквы
                 background=[('active', '#374785'), ('!disabled', '#374785')]   # Тёмно-синий фон
                 )

        # Специальный стиль для кнопки "Выход"
        style.configure("Exit.TButton", 
                       padding=10,      
                       relief='flat',   
                       font=("Arial", 18),  
                       foreground="white",  
                       background="#6C3483",  # Фиолетовый цвет
                       width=15)          

        # Основной фрейм
        self.main_frame = tk.Frame(root, bg='#ECE9F2')
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Верхний заголовок
        title_label = tk.Label(self.main_frame,
                              text="Fate's Enigmas - Раскладики на Таро",
                              font=("Times New Roman", 48, "bold"),  
                              fg="#374785",
                              bg="#ECE9F2")
        title_label.pack(pady=(100, 80))

        # Две главные кнопки
        start_button = ttk.Button(self.main_frame, text="Начать расклад", command=self.select_spread)
        start_button.pack(pady=30)

        info_button = ttk.Button(self.main_frame, text="Информация о Таро", command=self.show_info)
        info_button.pack(pady=20)

        # Кнопка "Выход" на главной странице посередине
        exit_button = ttk.Button(self.main_frame, text="Выход", style="Exit.TButton", command=self.exit_app)
        exit_button.pack(pady=30)

    def show_info(self):
        """Сообщение с информацией о Таро."""
        messagebox.showinfo(
            "Информация",
            "Таро — один из способов исследования внутреннего мира человека, открывающий новые горизонты самоосознания."
        )

    def select_spread(self):
        """Выбор расклада."""
        self.clear_main_frame()

        # Предложите выбрать расклад
        label = tk.Label(self.main_frame, 
                        text="Выберите интересующий Вас расклад:", 
                        font=("Times New Roman", 36, "bold"),
                        fg="#374785",
                        bg="#ECE9F2")
        label.pack(pady=60)

        # Распространённые типы раскладов
        spreads = ["Общий расклад", "Любовный расклад", "Финансовый расклад", "Вопросы Да/Нет"]

        # Ставим кнопки вертикально
        for spread in spreads:
            btn = ttk.Button(self.main_frame, text=spread, command=lambda s=spread: self.process_spread(s))
            btn.pack(pady=15)

        # Кнопка "Выход" внизу справа
        exit_button = ttk.Button(self.main_frame, text="Выход", style="Exit.TButton", command=self.exit_app)
        exit_button.place(relx=0.95, rely=0.95, anchor=tk.SE)  # Правый нижний угол

    def process_spread(self, spread_type):
        """Реагирование на выбор определённого расклада."""
        if spread_type == 'Вопросы Да/Нет':
            self.yes_no_result(spread_type)
        else:
            self.pick_random_cards(spread_type)

    def yes_no_result(self, spread_type):
        """Результат расклада 'Да/Нет'."""
        self.clear_main_frame()

        # Название блока
        result_label = tk.Label(self.main_frame, 
                               text="Ответ на Ваш вопрос:", 
                               font=("Times New Roman", 30, "bold"), 
                               fg="#374785", 
                               bg="#ECE9F2")
        result_label.pack(pady=30)

        # Генерация случайного ответа
        answer = random.choice(['Да', 'Нет'])
        answer_label = tk.Label(self.main_frame, 
                               text=answer, 
                               font=("Times New Roman", 32, "bold"), 
                               fg="#374785", 
                               bg="#ECE9F2")
        answer_label.pack(pady=20)

        # Кнопка возврата внизу по центру
        back_button = ttk.Button(self.main_frame, text="Вернуться к выбору", command=self.select_spread)
        back_button.pack(side=tk.BOTTOM, pady=20)

        # Кнопка "Выход" внизу справа
        exit_button = ttk.Button(self.main_frame, text="Выход", style="Exit.TButton", command=self.exit_app)
        exit_button.place(relx=0.95, rely=0.95, anchor=tk.SE)  # Правый нижний угол

    def pick_random_cards(self, spread_type):
        """Генерация случайных карт и отображение их на экране."""
        self.clear_main_frame()

        # Название расклада
        result_label = tk.Label(self.main_frame, 
                               text=f"{spread_type}", 
                               font=("Times New Roman", 30, "bold"), 
                               fg="#374785", 
                               bg="#ECE9F2")
        result_label.pack(pady=30)

        def get_random_cards(self, spread):
            self.spread_frame.pack_forget()

        # Генерируем три случайные карты
        try:
            selected_cards = self.card_database.get_random_cards(3)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
            return

        # Оформляем блок с тремя колонками для карт
        frame = tk.Frame(self.main_frame, bg="#ECE9F2")
        frame.pack(fill=tk.X, pady=10)

        # Распределяем карты по горизонтали
        for idx, card in enumerate(selected_cards):
            subframe = tk.Frame(frame, bg="#ECE9F2")
            subframe.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=20)

            # Выводим описание карты
            description = card["description"] or "Описание отсутствует"
            card_label = tk.Label(subframe, 
                                 text=f"Карта №{idx+1}\n\n{description}",
                                 font=("Times New Roman", 18), 
                                 fg="#374785", 
                                 bg="#ECE9F2",
                                 justify="left")
            card_label.pack()

        # Кнопка возврата внизу по центру
        back_button = ttk.Button(self.main_frame, text="Вернуться к выбору", command=self.select_spread)
        back_button.pack(side=tk.BOTTOM, pady=20)

        # Кнопка "Выход" внизу справа
        exit_button = ttk.Button(self.main_frame, text="Выход", style="Exit.TButton", command=self.exit_app)
        exit_button.place(relx=0.95, rely=0.95, anchor=tk.SE)  # Правый нижний угол

    def clear_main_frame(self):
        """Очистка содержания фрейма."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def return_to_start_screen(self):
        """Возвращение на стартовую страницу приложения."""
        self.clear_main_frame()
        self.__init__(self.root)

    def exit_app(self):
        """Завершение работы приложения."""
        self.root.quit()


# Запуск приложения
if __name__ == "__main__":
    window = tk.Tk()
    window.attributes('-fullscreen', True)  # Режим на весь экран
    window.bind('<Escape>', lambda event: window.attributes('-fullscreen', False))  # Esc для выхода из полноэкранного режима
    window.config(bg='#ECE9F2')  # Приятный голубой фон
    app = TarotApp(window)
    window.mainloop()