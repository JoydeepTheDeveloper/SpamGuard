
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
import csv
import os

from model import SpamDetector


# ---------------------------------
# APPLICATION CONFIGURATION
# ---------------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

FONT = "JetBrains Mono"

BG = "#0B1120"
SIDEBAR = "#111827"
PANEL = "#172033"
PANEL_LIGHT = "#1E293B"

BLUE = "#38BDF8"
GREEN = "#4ADE80"
RED = "#F87171"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"


class SpamDetectorApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SpamGuard | Email Security")
        self.geometry("1150x800")
        self.minsize(950, 700)
        self.configure(fg_color=BG)

        # Load saved model or train if missing
        self.detector = SpamDetector()

        self.last_email = None
        self.last_prediction = None
        self.last_subject = ""

        self.history = []

        self.create_layout()
        self.update_model_statistics()

    # ---------------------------------
    # FONT HELPER
    # ---------------------------------

    def font(self, size=12, weight="normal"):
        return ctk.CTkFont(
            family=FONT,
            size=size,
            weight=weight
        )

    # ---------------------------------
    # MAIN LAYOUT
    # ---------------------------------

    def create_layout(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=SIDEBAR
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Main content
        self.main = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )

        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20
        )

        self.create_sidebar()
        self.create_dashboard()

    # ---------------------------------
    # SIDEBAR
    # ---------------------------------

    def create_sidebar(self):

        ctk.CTkLabel(
            self.sidebar,
            text="◈ SPAMGUARD",
            font=self.font(20, "bold"),
            text_color=BLUE
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="EMAIL SECURITY SYSTEM",
            font=self.font(9),
            text_color=MUTED
        ).pack(pady=(0, 35))

        self.nav_buttons = {}

        for name, icon in [
            ("Dashboard", "⌂"),
            ("Email Analyzer", "✉"),
            ("History", "◷"),
            ("Model Info", "⚙")
        ]:

            button = ctk.CTkButton(
                self.sidebar,
                text=f"{icon}  {name}",
                anchor="w",
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=PANEL_LIGHT,
                text_color=TEXT,
                font=self.font(12),
                command=lambda n=name: self.navigate(n)
            )

            button.pack(fill="x", padx=15, pady=5)
            self.nav_buttons[name] = button

        ctk.CTkFrame(
            self.sidebar,
            height=2,
            fg_color=PANEL_LIGHT
        ).pack(fill="x", padx=15, pady=25)

        ctk.CTkLabel(
            self.sidebar,
            text="SYSTEM STATUS",
            font=self.font(10, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=20)

        self.sidebar_status = ctk.CTkLabel(
            self.sidebar,
            text="● MODEL READY",
            font=self.font(10),
            text_color=GREEN
        )

        self.sidebar_status.pack(anchor="w", padx=20, pady=10)

        ctk.CTkLabel(
            self.sidebar,
            text="v1.0.0\nBuilt with Python",
            font=self.font(9),
            text_color=MUTED
        ).pack(side="bottom", pady=20)

    # ---------------------------------
    # DASHBOARD
    # ---------------------------------

    def create_dashboard(self):

        self.header = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.header.pack(fill="x", pady=(0, 20))

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=self.font(25, "bold"),
            text_color=TEXT
        )

        self.page_title.pack(anchor="w")

        self.page_subtitle = ctk.CTkLabel(
            self.header,
            text="AI-powered email classification system",
            font=self.font(11),
            text_color=MUTED
        )

        self.page_subtitle.pack(anchor="w", pady=5)

        # Statistics cards
        self.stats_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.stats_frame.pack(fill="x", pady=(0, 20))

        self.accuracy_value = self.create_stat_card(
            self.stats_frame,
            "MODEL ACCURACY",
            "N/A"
        )

        self.dataset_value = self.create_stat_card(
            self.stats_frame,
            "TESTED EMAILS",
            "0"
        )

        self.algorithm_value = self.create_stat_card(
            self.stats_frame,
            "ALGORITHM",
            "MNB"
        )

        # Main content container
        self.content_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.content_frame.pack(
            fill="both",
            expand=True
        )

        self.create_analyzer()

        self.history_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color=PANEL,
            corner_radius=12
        )

        self.history_frame.pack(
            fill="both",
            expand=True,
            pady=(15, 0)
        )

        self.create_history_section()

    # ---------------------------------
    # STATISTICS CARDS
    # ---------------------------------

    def create_stat_card(self, parent, title, value):

        card = ctk.CTkFrame(
            parent,
            fg_color=PANEL,
            corner_radius=12
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=self.font(9),
            text_color=MUTED
        ).pack(anchor="w", padx=15, pady=(15, 5))

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=self.font(19, "bold"),
            text_color=BLUE
        )

        value_label.pack(anchor="w", padx=15, pady=(0, 15))

        return value_label

    # ---------------------------------
    # EMAIL ANALYZER
    # ---------------------------------

    def create_analyzer(self):

        self.analyzer_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color=PANEL,
            corner_radius=12
        )

        self.analyzer_frame.pack(fill="both", expand=True)

        ctk.CTkLabel(
            self.analyzer_frame,
            text="01 / EMAIL ANALYZER",
            font=self.font(13, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=20, pady=(20, 15))

        # Subject
        ctk.CTkLabel(
            self.analyzer_frame,
            text="EMAIL SUBJECT",
            font=self.font(10, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=20)

        self.subject_entry = ctk.CTkEntry(
            self.analyzer_frame,
            height=42,
            placeholder_text="Enter email subject...",
            font=self.font(11),
            fg_color=PANEL_LIGHT,
            border_color="#334155"
        )

        self.subject_entry.pack(
            fill="x",
            padx=20,
            pady=(5, 15)
        )

        # Email body
        ctk.CTkLabel(
            self.analyzer_frame,
            text="EMAIL MESSAGE",
            font=self.font(10, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=20)

        self.email_text = ctk.CTkTextbox(
            self.analyzer_frame,
            height=135,
            font=self.font(11),
            fg_color=PANEL_LIGHT,
            border_color="#334155",
            wrap="word"
        )

        self.email_text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 10)
        )

        # ---------------------------------
        # FOUR EQUAL-SIZED BUTTONS
        # ---------------------------------

        action_frame = ctk.CTkFrame(
            self.analyzer_frame,
            fg_color="transparent"
        )

        action_frame.pack(
            fill="x",
            padx=20,
            pady=(8, 18)
        )

        action_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1,
            uniform="action_buttons"
        )

        button_style = {
            "height": 42,
            "corner_radius": 8,
            "font": self.font(10, "bold")
        }

        ctk.CTkButton(
            action_frame,
            text="SAMPLE SPAM",
            fg_color="#7F1D1D",
            hover_color="#991B1B",
            command=self.load_spam_sample,
            **button_style
        ).grid(
            row=0,
            column=0,
            padx=5,
            sticky="ew"
        )

        ctk.CTkButton(
            action_frame,
            text="SAMPLE HAM",
            fg_color="#14532D",
            hover_color="#166534",
            command=self.load_ham_sample,
            **button_style
        ).grid(
            row=0,
            column=1,
            padx=5,
            sticky="ew"
        )

        ctk.CTkButton(
            action_frame,
            text="▶ ANALYZE EMAIL",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.analyze_email,
            **button_style
        ).grid(
            row=0,
            column=2,
            padx=5,
            sticky="ew"
        )

        ctk.CTkButton(
            action_frame,
            text="CLEAR",
            fg_color=PANEL_LIGHT,
            hover_color="#334155",
            command=self.clear_fields,
            **button_style
        ).grid(
            row=0,
            column=3,
            padx=5,
            sticky="ew"
        )

        # ---------------------------------
        # RESULT AREA
        # ---------------------------------

        self.result_frame = ctk.CTkFrame(
            self.analyzer_frame,
            fg_color=PANEL_LIGHT,
            corner_radius=12
        )

        self.result_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        self.result_label = ctk.CTkLabel(
            self.result_frame,
            text="WAITING FOR INPUT",
            font=self.font(19, "bold"),
            text_color=MUTED
        )

        self.result_label.pack(
            pady=(22, 18)
        )

        # Confidence heading and percentage
        confidence_header = ctk.CTkFrame(
            self.result_frame,
            fg_color="transparent"
        )

        confidence_header.pack(
            fill="x",
            padx=30,
            pady=(5, 12)
        )

        ctk.CTkLabel(
            confidence_header,
            text="MODEL CONFIDENCE",
            font=self.font(11, "bold"),
            text_color=MUTED
        ).pack(side="left")

        self.confidence_label = ctk.CTkLabel(
            confidence_header,
            text="--%",
            font=self.font(23, "bold"),
            text_color=TEXT
        )

        self.confidence_label.pack(side="right")

        # Larger confidence progress bar
        self.progress = ctk.CTkProgressBar(
            self.result_frame,
            height=16,
            corner_radius=8,
            progress_color=BLUE,
            fg_color="#334155"
        )

        self.progress.set(0)

        self.progress.pack(
            fill="x",
            padx=30,
            pady=(0, 8)
        )

        ctk.CTkLabel(
            self.result_frame,
            text="Prediction confidence score",
            font=self.font(9),
            text_color=MUTED
        ).pack(
            anchor="w",
            padx=30,
            pady=(0, 22)
        )

        # ---------------------------------
        # FEEDBACK BUTTONS
        # ---------------------------------

        feedback_frame = ctk.CTkFrame(
            self.analyzer_frame,
            fg_color="transparent"
        )

        feedback_frame.pack(pady=(0, 15))

        self.ham_button = ctk.CTkButton(
            feedback_frame,
            text="Actually HAM",
            width=140,
            font=self.font(9),
            fg_color="#166534",
            hover_color="#15803D",
            state="disabled",
            command=lambda: self.save_feedback("ham")
        )

        self.ham_button.pack(side="left", padx=5)

        self.spam_button = ctk.CTkButton(
            feedback_frame,
            text="Actually SPAM",
            width=140,
            font=self.font(9),
            fg_color="#991B1B",
            hover_color="#B91C1C",
            state="disabled",
            command=lambda: self.save_feedback("spam")
        )

        self.spam_button.pack(side="left", padx=5)

    # ---------------------------------
    # HISTORY
    # ---------------------------------

    def create_history_section(self):

        ctk.CTkLabel(
            self.history_frame,
            text="02 / RECENT ANALYSIS",
            font=self.font(12, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=20, pady=15)

        self.history_list = ctk.CTkScrollableFrame(
            self.history_frame,
            fg_color="transparent",
            height=100
        )

        self.history_list.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self.history_empty = ctk.CTkLabel(
            self.history_list,
            text="No emails analyzed yet.",
            font=self.font(10),
            text_color=MUTED
        )

        self.history_empty.pack(pady=15)

    def add_history(self, subject, prediction, confidence):

        self.history.append({
            "subject": subject or "(No subject)",
            "prediction": prediction,
            "confidence": confidence
        })

        if self.history_empty.winfo_exists():
            self.history_empty.destroy()

        card = ctk.CTkFrame(
            self.history_list,
            fg_color=PANEL_LIGHT,
            corner_radius=8
        )

        card.pack(fill="x", pady=4, padx=5)

        color = RED if prediction == "spam" else GREEN

        ctk.CTkLabel(
            card,
            text=prediction.upper(),
            font=self.font(10, "bold"),
            text_color=color,
            width=85
        ).pack(side="left", padx=10, pady=12)

        ctk.CTkLabel(
            card,
            text=subject[:45],
            font=self.font(9),
            text_color=TEXT
        ).pack(side="left", padx=5)

        ctk.CTkLabel(
            card,
            text=f"{confidence:.1f}%",
            font=self.font(10),
            text_color=BLUE
        ).pack(side="right", padx=15)

        self.dataset_value.configure(
            text=str(len(self.history))
        )

    # ---------------------------------
    # MODEL STATISTICS
    # ---------------------------------

    def update_model_statistics(self):

        accuracy = self.detector.accuracy

        if accuracy is not None:
            self.accuracy_value.configure(
                text=f"{accuracy * 100:.2f}%"
            )

        report = self.detector.report

        self.model_report = report

    # ---------------------------------
    # NAVIGATION
    # ---------------------------------

    def navigate(self, page):

        # Hide currently displayed content
        for widget in self.content_frame.winfo_children():
            widget.pack_forget()

        if page == "Dashboard":

            self.page_title.configure(text="Dashboard")
            self.page_subtitle.configure(
                text="AI-powered email classification system"
            )

            self.analyzer_frame.pack(
                fill="both",
                expand=True
            )

            self.history_frame.pack(
                fill="both",
                expand=True,
                pady=(15, 0)
            )

        elif page == "Email Analyzer":

            self.page_title.configure(text="Email Analyzer")
            self.page_subtitle.configure(
                text="Paste and analyze email messages"
            )

            self.analyzer_frame.pack(
                fill="both",
                expand=True
            )

        elif page == "History":

            self.page_title.configure(text="Analysis History")
            self.page_subtitle.configure(
                text="Previously analyzed emails"
            )

            self.history_frame.pack(
                fill="both",
                expand=True
            )

        elif page == "Model Info":

            self.show_model_info()

    def show_model_info(self):

        self.page_title.configure(text="Model Information")
        self.page_subtitle.configure(
            text="Machine learning model performance"
        )

        # Destroy only the previous model-info panel
        if hasattr(self, "model_info_frame"):
            self.model_info_frame.destroy()

        self.model_info_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color=PANEL,
            corner_radius=12
        )

        self.model_info_frame.pack(
            fill="both",
            expand=True
        )

        info = self.model_info_frame

        ctk.CTkLabel(
            info,
            text="MODEL CONFIGURATION",
            font=self.font(14, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=25, pady=25)

        details = [
            ("Algorithm", "Multinomial Naive Bayes"),
            ("Feature Extraction", "TF-IDF Vectorizer"),
            ("Maximum Features", "10,000"),
            ("N-gram Range", "(1, 2)"),
            ("Stop Words", "English"),
            ("Training Split", "80%"),
            ("Testing Split", "20%"),
        ]

        for key, value in details:

            row = ctk.CTkFrame(
                info,
                fg_color=PANEL_LIGHT,
                corner_radius=8
            )

            row.pack(fill="x", padx=20, pady=5)

            ctk.CTkLabel(
                row,
                text=key,
                font=self.font(10),
                text_color=MUTED
            ).pack(side="left", padx=15, pady=12)

            ctk.CTkLabel(
                row,
                text=value,
                font=self.font(10, "bold"),
                text_color=TEXT
            ).pack(side="right", padx=15)

        report = self.model_report

        if report:

            ctk.CTkLabel(
                info,
                text="CLASSIFICATION METRICS",
                font=self.font(12, "bold"),
                text_color=BLUE
            ).pack(anchor="w", padx=25, pady=(25, 10))

            for label in ["Ham", "Spam"]:

                metrics = report.get(label, {})

                values = (
                    f"Precision: {metrics.get('precision', 0):.3f}   "
                    f"Recall: {metrics.get('recall', 0):.3f}   "
                    f"F1: {metrics.get('f1-score', 0):.3f}"
                )

                ctk.CTkLabel(
                    info,
                    text=f"{label}: {values}",
                    font=self.font(9),
                    text_color=TEXT
                ).pack(anchor="w", padx=25, pady=5)

    # ---------------------------------
    # SAMPLE EMAILS
    # ---------------------------------

    def load_spam_sample(self):

        self.subject_entry.delete(0, "end")
        self.email_text.delete("1.0", "end")

        self.subject_entry.insert(
            0,
            "Congratulations! You won a prize!"
        )

        self.email_text.insert(
            "1.0",
            "You have been selected to receive a free reward. "
            "Click the link below to claim your prize now!"
        )

    def load_ham_sample(self):

        self.subject_entry.delete(0, "end")
        self.email_text.delete("1.0", "end")

        self.subject_entry.insert(
            0,
            "Meeting schedule for tomorrow"
        )

        self.email_text.insert(
            "1.0",
            "Hello team, our meeting is scheduled for tomorrow "
            "at 10 AM. Please review the attached agenda before "
            "joining. Regards."
        )

    # ---------------------------------
    # ANALYZE EMAIL
    # ---------------------------------

    def analyze_email(self):

        subject = self.subject_entry.get().strip()
        body = self.email_text.get("1.0", "end").strip()

        if not subject and not body:
            messagebox.showwarning(
                "Missing Input",
                "Please enter an email subject or message."
            )
            return

        email = f"Subject: {subject}\nMessage: {body}"

        try:

            prediction, confidence = (
                self.detector.predict_spam(email)
            )

            prediction = prediction.lower().strip()
            confidence = float(confidence)

            self.last_email = email
            self.last_prediction = prediction
            self.last_subject = subject

            if prediction == "spam":

                self.result_label.configure(
                    text="⚠ SPAM DETECTED",
                    text_color=RED
                )

                self.progress.configure(
                    progress_color=RED
                )

            else:

                self.result_label.configure(
                    text="✓ SAFE EMAIL (HAM)",
                    text_color=GREEN
                )

                self.progress.configure(
                    progress_color=GREEN
                )

            self.confidence_label.configure(
                text=f"{confidence:.2f}%"
            )

            self.progress.set(
                max(0, min(100, confidence)) / 100
            )

            self.ham_button.configure(state="normal")
            self.spam_button.configure(state="normal")

            self.add_history(
                subject,
                prediction,
                confidence
            )

        except Exception as e:

            messagebox.showerror(
                "Analysis Error",
                str(e)
            )

    # ---------------------------------
    # FEEDBACK
    # ---------------------------------

    def save_feedback(self, actual_label):

        if not self.last_email:
            return

        if actual_label == self.last_prediction:

            messagebox.showinfo(
                "Feedback",
                "This matches the model prediction. "
                "Select the opposite label if it was incorrect."
            )
            return

        filename = "feedback.csv"
        file_exists = os.path.isfile(filename)

        try:

            with open(
                filename,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow([
                        "Timestamp",
                        "Message",
                        "Predicted",
                        "Actual"
                    ])

                writer.writerow([
                    datetime.now().isoformat(timespec="seconds"),
                    self.last_email,
                    self.last_prediction,
                    actual_label
                ])

            messagebox.showinfo(
                "Feedback Saved",
                "Thank you! Feedback saved successfully."
            )

            self.ham_button.configure(state="disabled")
            self.spam_button.configure(state="disabled")

        except Exception as e:

            messagebox.showerror(
                "Feedback Error",
                str(e)
            )

    # ---------------------------------
    # CLEAR
    # ---------------------------------

    def clear_fields(self):

        self.subject_entry.delete(0, "end")
        self.email_text.delete("1.0", "end")

        self.result_label.configure(
            text="WAITING FOR INPUT",
            text_color=MUTED
        )

        self.confidence_label.configure(
            text="--%"
        )

        self.progress.set(0)
        self.progress.configure(
            progress_color=BLUE
        )

        self.ham_button.configure(state="disabled")
        self.spam_button.configure(state="disabled")

        self.last_email = None
        self.last_prediction = None
        self.last_subject = ""


# ---------------------------------
# RUN APPLICATION
# ---------------------------------

def run_app():

    app = SpamDetectorApp()
    app.mainloop()


if __name__ == "__main__":
    run_app()
