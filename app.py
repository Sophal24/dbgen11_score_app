import gradio as gr
import requests


# ============================================================
# CONFIGURATION
# ============================================================

# API_URL = "YOUR_GOOGLE_APPS_SCRIPT_URL"

API_URL = "https://script.google.com/macros/s/AKfycbwSkuKxZIN1QBolNc_rW9e15DNIFGAaxCZW0fyH4-O7Gy5z8_wPGzV9CsFAPMQyXLK3ng/exec"

# ============================================================
# SEARCH STUDENT
# ============================================================

def search_student(student_id):

    # Remove spaces
    student_id = str(student_id).strip()

    # --------------------------------------------------------
    # Empty Student ID
    # --------------------------------------------------------

    if not student_id:

        return (
            "⚠️ Please enter your Student ID.",
            "",
            "",
            "",
            "",
            None,
            None,
            None,
            None,
            None
        )

    # --------------------------------------------------------
    # Call Google Apps Script
    # --------------------------------------------------------

    try:

        response = requests.get(
            API_URL,
            params={
                "student_id": student_id
            },
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

    except Exception as e:

        print("Error:", e)

        return (
            "❌ Unable to connect to the score system.",
            "",
            "",
            "",
            "",
            None,
            None,
            None,
            None,
            None
        )

    # --------------------------------------------------------
    # Student Not Found
    # --------------------------------------------------------

    if not result.get("success"):

        return (
            "❌ Student ID not found. Please check your ID.",
            "",
            "",
            "",
            "",
            None,
            None,
            None,
            None,
            None
        )

    # --------------------------------------------------------
    # Get student data
    # --------------------------------------------------------

    data = result["data"]

    return (
        "✅ Result found.",

        data.get("Student ID", ""),

        data.get("Name in English", ""),

        data.get("Name in Khmer", ""),

        data.get("Gender", ""),

        data.get("Attendent (10%)", 0),

        data.get("Assignment (20%)", 0),

        data.get("Midterm (30%)", 0),

        data.get("Final Project (40%)", 0),

        data.get("Total", 0)
    )


# ============================================================
# CSS
# ============================================================

css = """

/* Full screen */
.gradio-container {
    max-width: 1400px !important;
    width: 100% !important;
    margin: 0 auto !important;
    padding: 20px 40px !important;
}


/* Header */
.header {
    text-align: center;
    padding: 30px 0 25px 0;
}

.header h1 {
    font-size: 40px;
    margin-bottom: 8px;
}

.header p {
    font-size: 18px;
    color: #6b7280;
}


/* Search area */
.search-area {
    background: #f8f9fa;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 25px;
}


/* Result card */
.result-card {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 20px;
    padding: 30px;
}


/* Student name */
.student-name {
    font-size: 28px;
    font-weight: 700;
}


/* Student information */
.student-info {
    color: #6b7280;
    font-size: 16px;
}


/* Score boxes */
.score-box {
    background: #f8f9fa;
    border-radius: 14px;
    padding: 10px;
}


/* Total */
.total-box {
    background: #2563eb;
    color: white;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    margin-top: 15px;
}

.total-label {
    font-size: 16px;
}

.total-score {
    font-size: 48px;
    font-weight: 700;
}


/* Footer */
.footer {
    text-align: center;
    color: #9ca3af;
    font-size: 14px;
    margin-top: 25px;
}


/* Mobile */
@media (max-width: 700px) {

    .gradio-container {
        padding: 15px !important;
    }

    .header h1 {
        font-size: 30px;
    }

    .header p {
        font-size: 15px;
    }

    .result-card {
        padding: 20px;
    }

}
"""


# ============================================================
# GRADIO APP
# ============================================================

with gr.Blocks(
    title="Student Score Checker",
    css=css,
    theme=gr.themes.Soft(
        primary_hue="blue"
    )
) as demo:

    # ========================================================
    # HEADER
    # ========================================================

    gr.HTML(
        """
        <div class="header">

            <div style="font-size:42px;">
                🎓
            </div>

            <h1>
                Student Score Checker
            </h1>

            <p>
                Enter your Student ID to view your personal result
            </p>

        </div>
        """
    )


    # ========================================================
    # SEARCH
    # ========================================================

    with gr.Row(
        elem_classes="search-area"
    ):

        student_id = gr.Textbox(
            label="Student ID",
            placeholder="Example: DS001",
            scale=5
        )

        search_button = gr.Button(
            "🔍 Check Score",
            variant="primary",
            size="lg",
            scale=1
        )


    # ========================================================
    # STATUS
    # ========================================================

    status = gr.Markdown(
        ""
    )


    # ========================================================
    # RESULT CARD
    # ========================================================

    with gr.Column(
        elem_classes="result-card"
    ):

        # ----------------------------------------------------
        # STUDENT INFORMATION
        # ----------------------------------------------------

        gr.Markdown(
            "### 👤 Student Information"
        )

        with gr.Row():

            student_id_result = gr.Textbox(
                label="Student ID",
                interactive=False
            )

            student_name = gr.Textbox(
                label="Name",
                interactive=False
            )

        with gr.Row():

            student_name_khmer = gr.Textbox(
                label="Name in Khmer",
                interactive=False
            )

            student_gender = gr.Textbox(
                label="Gender",
                interactive=False
            )


        # ----------------------------------------------------
        # DIVIDER
        # ----------------------------------------------------

        gr.Markdown("---")


        # ----------------------------------------------------
        # SCORE
        # ----------------------------------------------------

        gr.Markdown(
            "### 📊 Score"
        )

        with gr.Row():

            attendance = gr.Number(
                label="Attendance / 10",
                interactive=False
            )

            assignment = gr.Number(
                label="Assignment / 20",
                interactive=False
            )

        with gr.Row():

            midterm = gr.Number(
                label="Midterm / 30",
                interactive=False
            )

            final_project = gr.Number(
                label="Final Project / 40",
                interactive=False
            )


        # ----------------------------------------------------
        # TOTAL
        # ----------------------------------------------------

        gr.HTML(
            """
            <div class="total-box">

                <div class="total-label">
                    TOTAL SCORE
                </div>

            </div>
            """
        )

        total = gr.Number(
            label="Total / 100",
            interactive=False
        )


    # ========================================================
    # FOOTER
    # ========================================================

    gr.HTML(
        """
        <div class="footer">

            Please make sure your Student ID is correct.
            <br>
            If you believe your result is incorrect,
            please contact your instructor.

        </div>
        """
    )


    # ========================================================
    # OUTPUTS
    # ========================================================

    outputs = [

        status,

        student_id_result,
        student_name,
        student_name_khmer,
        student_gender,

        attendance,
        assignment,
        midterm,
        final_project,

        total
    ]


    # ========================================================
    # CHECK BUTTON
    # ========================================================

    search_button.click(
        fn=search_student,
        inputs=student_id,
        outputs=outputs
    )


    # ========================================================
    # ENTER KEY
    # ========================================================

    student_id.submit(
        fn=search_student,
        inputs=student_id,
        outputs=outputs
    )


# ============================================================
# LAUNCH
# ============================================================

# if __name__ == "__main__":

#     demo.launch()
if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 7860))

    demo.launch(
        server_name="0.0.0.0",
        server_port=port
    )