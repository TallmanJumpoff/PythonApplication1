from fpdf import FPDF

# PDF class
class BellyFatPDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Beginner Belly Fat Workout Guide", ln=True, align="C")
        self.ln(10)

    def chapter_title(self, title):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, title, ln=True)
        self.ln(3)

    def chapter_body(self, body):
        self.set_font("Arial", "", 11)
        self.multi_cell(0, 10, body)
        self.ln()

# Create PDF instance
pdf = BellyFatPDF()
pdf.add_page()

# Content sections
sections = {
    "Introduction": (
        "This beginner workout plan is focused on burning belly fat through full-body fat loss "
        "and core engagement. Combine these exercises with a healthy diet and consistency for best results."
    ),
    "Warm-Up (5 Minutes)": (
        "- Jumping Jacks - 1 minute\n"
        "- Arm Circles - 30 seconds\n"
        "- High Knees - 1 minute\n"
        "- Leg Swings & Torso Twists - 1 minute\n"
        "- Light jogging or walking in place - 1 minute"
    ),
    "Workout Routine (Repeat 2–3 Times)": (
        "1. Mountain Climbers - 3 sets of 30 seconds\n"
        "2. Plank - 3 sets of 30 seconds\n"
        "3. Bicycle Crunches - 3 sets of 15 reps per side\n"
        "4. Russian Twists - 3 sets of 20 reps\n"
        "5. Flutter Kicks - 3 sets of 20 seconds\n"
        "6. Standing Side Crunches - 3 sets of 15 reps per side\n"
        "7. Burpees - 2 sets of 10 reps"
    ),
    "Cool Down (3–5 Minutes)": (
        "- Cobra Stretch - 30 seconds\n"
        "- Child's Pose - 30 seconds\n"
        "- Torso Twist Stretch - 30 seconds each side\n"
        "- Deep Breathing and Relaxation - 2 minutes"
    ),
    "Tips for Best Results": (
        "- Do this workout 3–5 times a week\n"
        "- Pair with a calorie-controlled, high-protein diet\n"
        "- Avoid sugar and processed foods\n"
        "- Stay hydrated (2–3L water/day)\n"
        "- Sleep 7–8 hours per night\n"
        "- Add daily walking or light cardio on rest days"
    )
}

# Add sections to PDF
for title, body in sections.items():
    pdf.chapter_title(title)
    pdf.chapter_body(body)

# Save PDF
output_path = "C:\Users\tshep\OneDrive\Desktop\PythonApplication1\Belly_Fat_Workout_Guide.pdf"
try:
    pdf.output(output_path)
    print(f"PDF saved successfully at {output_path}")
except Exception as e:
    print(f"Error saving PDF: {str(e)}")

