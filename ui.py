
THEME_COLOR = "#375362"
from tkinter import *
from PIL import Image, ImageTk  # Import PIL
from quiz_brain import QuizBrain
class Userinterface:
    def __init__(self, quiz_brain: QuizBrain):

        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("QuizApp/dotman")
        self.window.geometry("350x550")
        self.window.config(bg="#375362")


        # Name entry screen
        self.name_label = Label(self.window, text="Enter your name:", bg="#375362", fg="white", font=("Arial", 14))
        self.name_label.pack(pady=20)

        self.name_entry = Entry(self.window, font=("Arial", 14))
        self.name_entry.focus()
        self.name_entry.pack(pady=10)


        self.start_button = Button(self.window, text="Start Quiz", command=self.start_quiz)
        self.start_button.pack(pady=20)


        self.window.mainloop()


    def start_quiz(self):
        name = self.name_entry.get().strip()
        if not name:
            return  # ignore if name is empty
        self.quiz.set_user_name(name)

        # Here Remove name entry widgets
        self.name_label.destroy()
        self.name_entry.destroy()
        self.start_button.destroy()

        # Load JPEG image using PIL
        pil_image = Image.open("backgd2.jpeg")
        self.background = ImageTk.PhotoImage(pil_image)

        # Create canvas and display image
        self.canvas = Canvas(width=300, height=250, bg=THEME_COLOR)
        self.canvas.create_image(150, 125, image=self.background)
        self.canvas.grid(row=1, column=1, columnspan=2, pady=50)

        # score label
        self.score_label = Label(text="Score: 0", fg="white", bg=THEME_COLOR, font=("Arial", 12))
        self.score_label.grid(row=0, column=1)

        # Set window background color
        self.window.config(padx=15, pady=15, bg=THEME_COLOR)
        self.quest_text = self.canvas.create_text(150,
                                                  100,
                                                  width=280,
                                                  text="Welcome to QuizApp",
                                                  font=("Arial", 15, "bold"),
                                                  fill="white")

        # creating buttons
        true_image = PhotoImage(file="images/true.png")
        self.true_button = Button(image=true_image, highlightthickness=0, command=self.true_pressed)
        self.true_button.image = true_image
        self.true_button.grid(row=2, column=2)
        self.button_labell = Label(text="True", font=("Ariel", 15), bg=THEME_COLOR)
        self.button_labell.grid(row=3, column=2)

        false_image = PhotoImage(file="images/false.png")
        self.false_button = Button(image=false_image, highlightthickness=0, command=self.false_pressed)
        self.false_button.image = false_image
        self.false_button.grid(row=2, column=1)
        self.button_label = Label(text="False", font=("Ariel", 15), bg=THEME_COLOR)
        self.button_label.grid(row=3, column=1)


        self.get_next_question()

        # getting next question

    def get_next_question(self):
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.quest_text, text=q_text)
            self.score_label.config(text=f"Score: {self.quiz.score}")
        else:
            self.canvas.itemconfig(self.quest_text, text="Quiz Complete!")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")
            self.quiz.save_score_to_file()

    def true_pressed(self):
        is_correct = self.quiz.check_answer("True")
        self.give_feedback(is_correct)
    def false_pressed(self):
        self.give_feedback(self.quiz.check_answer("False"))

    def give_feedback(self, is_correct):
        if is_correct:
            feedback_image = PhotoImage(file="images/true.png")  # create this icon
        else:
            feedback_image = PhotoImage(file="images/false.png")

        self.feedback_image = feedback_image  # save a reference to prevent garbage collection
        self.feedback_icon = self.canvas.create_image(150, 200, image=self.feedback_image)

        self.window.after(1000, self.reset_feedback)


    def reset_feedback(self):
        self.canvas.delete(self.feedback_icon)
        self.get_next_question()





# from tkinter import *
# class Userinterface:
#     def __init__(self):
#         self.window = Tk()
#         self.window.title("QuizApp/dotman")
#         self.window.config(padx=20, pady=20,)
#         self.canvas = Canvas(width=300, height= 250)
#         self.background = PhotoImage(file="quizapppic.jpeg")
#         self.canvas.create_image(150,250, image = self.background)
#         self.canvas.grid(row=0, column=0)
#
#
#
#         self.window.mainloop()
#
# ui = Userinterface()

# def give_feedback(self, is_correct):
    #     if is_correct:
    #         corect_image = PhotoImage(file="images/true.png")
    #     else:
    #         self.canvas.config(bg="red")
    #     self.window.after(1500, self.get_next_question)



