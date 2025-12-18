import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

# تنظیم رنگ پس‌زمینه
Window.clearcolor = (0.1, 0.1, 0.1, 1)

class QuizGame(BoxLayout):
    def __init__(self, **kwargs):  # اصلاح شد: اضافه شدن دو زیرخط و دو ستاره
        super(QuizGame, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 10

        self.num_questions = 5
        self.current_question_index = 0
        self.score = 0
        self.correct_answer = 0

        # بخش نمایش پیام‌ها
        self.label_info = Label(text="Welcome to Chat TST Quiz!", font_size='20sp', size_hint_y=None, height=50)
        self.add_widget(self.label_info)

        self.label_question = Label(text="Please enter your name to start", font_size='18sp')
        self.add_widget(self.label_question)

        # بخش ورودی کاربر
        self.user_input = TextInput(multiline=False, size_hint_y=None, height=50, halign='center', font_size='18sp')
        self.add_widget(self.user_input)

        # دکمه تایید
        self.submit_btn = Button(text="Start Game", size_hint_y=None, height=60, background_color=(0.2, 0.6, 1, 1))
        self.submit_btn.bind(on_press=self.handle_logic)
        self.add_widget(self.submit_btn)

        self.game_started = False

    def handle_logic(self, instance):
        if not self.game_started:
            name = self.user_input.text.strip()
            if name:
                self.label_info.text = f"Welcome {name}! Let's start."
                self.game_started = True
                self.submit_btn.text = "Submit Answer"
                self.user_input.text = ""
                self.next_question()
            else:
                self.label_info.text = "Please enter your name first!"
        else:
            self.check_answer()

    def next_question(self):
        if self.current_question_index < self.num_questions:
            self.current_question_index += 1
            
            # انتخاب نوع سوال (ضرب یا تقسیم)
            operation_choice = random.randint(0, 1)
            if operation_choice == 0:
                num1 = random.randint(2, 12)
                num2 = random.randint(2, 12)
                self.correct_answer = num1 * num2
                operator = "×"
            else:
                # برای تقسیم، ابتدا جواب را میسازیم تا عدد رند باشد
                self.correct_answer = random.randint(1, 10)
                num2 = random.randint(1, 10)
                num1 = self.correct_answer * num2
                operator = "÷"

            self.label_question.text = f"Question {self.current_question_index}:\nHow much is {num1} {operator} {num2}?"
            self.user_input.text = ""
            self.label_info.color = (1, 1, 1, 1) # برگرداندن رنگ متن به سفید برای سوال جدید
        else:
            self.show_final_result()

    def check_answer(self):
        try:
            user_val = float(self.user_input.text)
            if round(user_val, 2) == round(self.correct_answer, 2):
                self.score += 1
                self.label_info.text = "√ Correct! √"
                self.label_info.color = (0, 1, 0, 1) # سبز
            else:
                self.label_info.text = f"X Incorrect! Correct: {self.correct_answer} X"
                self.label_info.color = (1, 0, 0, 1) # قرمز
            
            self.next_question()
        except ValueError:
            self.label_info.text = "▲ Please enter a valid number ▲"
            self.label_info.color = (1, 0.5, 0, 1) # نارنجی برای اخطار

    def show_final_result(self):
        self.remove_widget(self.user_input)
        self.remove_widget(self.submit_btn)
        result_text = f"Final Score: {self.score} of {self.num_questions}\n"
        if self.score == self.num_questions:
            result_text += "Great! You answered all questions correctly. ☻"
        else:
            result_text += "Keep practicing! You'll get better. ╬"
            
        self.label_question.text = result_text
        self.label_info.text = "--- End of Test ---"
        self.label_info.color = (1, 1, 1, 1)

class QuizApp(App):
    def build(self):
        self.title = "MathMaster Quiz"
        return QuizGame()

if __name__ == '__main__': 
    QuizApp().run()