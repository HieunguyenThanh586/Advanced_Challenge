import json


def render():
    with open("challenge.json", encoding="utf-8") as src:
        data = json.load(src)

    row_lines = []
    for student in data["students"]:
        # Escape single quotes in ID for JavaScript
        escaped_id = student["id"].replace("'", "\\'")
        row_lines.append(
            f"            <tr onclick=\"selectStudent('{escaped_id}', this)\">"
            f"<td>{student['id']}</td><td>{student['studytime']}</td><td>{student['G3']}</td></tr>"
        )
    table_rows = "\n".join(row_lines)

    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{data['title']}</title>
    <style>
        /* Styles prototyped with GitHub Copilot */
        body {{ font-family: 'Segoe UI', sans-serif; max-width: 820px; margin: 40px auto; padding: 24px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 18px 0; }}
        th, td {{ border: 1px solid #444; padding: 8px 10px; text-align: left; }}
        th {{ background: #efefef; }}
        tr:hover {{ background: #fafafa; cursor: pointer; }}
        .selected {{ background: #ffe066 !important; }}
        .correct {{ background: #3fa34d !important; color: #fff; }}
        .incorrect {{ background: #d64550 !important; color: #fff; }}
        button {{ padding: 10px 18px; margin: 8px 6px; font-size: 15px; cursor: pointer; }}
        #result {{ margin-top: 18px; padding: 14px; border: 2px solid #333; display: none; }}
    </style>
</head>
<body>
    <h1>{data['title']}</h1>
    <p>{data['description']}</p>

    <h3>Question</h3>
    <p>{data['question']}</p>

    <h3>Data</h3>
    <p><em>Select a row before submitting.</em></p>
    <table id="dataTable">
        <tr><th>Student ID</th><th>Study Time (hrs/week)</th><th>Final Grade</th></tr>
{table_rows}
    </table>

    <h3>Hint</h3>
    <p>Identify the student whose grade deviates the most from others in the same study-time category.</p>

    <button onclick="checkAnswer()">Submit Answer</button>
    <button onclick="showAnswer()">Reveal Answer</button>
    <button onclick="resetSelection()">Reset</button>

    <div id="result"></div>

    <script>
        let selectedId = null;
        let selectedRow = null;
        const correctAnswer = '{data['answer_id']}';

        function selectStudent(id, row) {{
            if (selectedRow) {{
                selectedRow.classList.remove('selected');
            }}
            selectedId = id;
            selectedRow = row;
            row.classList.add('selected');
            document.getElementById('result').style.display = 'none';
        }}

        function checkAnswer() {{
            if (!selectedId) {{
                alert('Pick a student first.');
                return;
            }}
            const result = document.getElementById('result');
            if (selectedId === correctAnswer) {{
                selectedRow.classList.remove('selected');
                selectedRow.classList.add('correct');
                result.innerHTML = '<h3 style="margin:0;color:#3fa34d;">Correct</h3><p>{data['explanation']}</p>';
                result.style.borderColor = '#3fa34d';
            }} else {{
                selectedRow.classList.remove('selected');
                selectedRow.classList.add('incorrect');
                result.innerHTML = '<h3 style="margin:0;color:#d64550;">Not quite</h3><p>Look again at students who have the same study-time value. Which one’s grade stands out the most from the rest of that group?</p>';
                result.style.borderColor = '#d64550';
            }}
            result.style.display = 'block';
        }}

        function showAnswer() {{
            document.querySelectorAll('#dataTable tr').forEach(row => {{
                const firstCell = row.querySelector('td');
                if (firstCell && firstCell.textContent === correctAnswer) {{
                    row.classList.add('correct');
                }}
            }});
            const result = document.getElementById('result');
            result.innerHTML = '<h3 style="margin:0;">Answer: ' + correctAnswer + '</h3><p>{data['explanation']}</p>';
            result.style.borderColor = '#3fa34d';
            result.style.display = 'block';
        }}

        function resetSelection() {{
            selectedId = null;
            selectedRow = null;
            document.querySelectorAll('#dataTable tr').forEach(row => {{
                row.classList.remove('selected', 'correct', 'incorrect');
            }});
            document.getElementById('result').style.display = 'none';
        }}
    </script>
</body>
</html>"""

    with open("challenge.html", "w", encoding="utf-8") as dest:
        dest.write(html)

    # Generate markdown version
    md_rows = ["| Student ID | Study Time (hrs/week) | Final Grade |",
               "|------------|----------------------|-------------|"]
    for student in data["students"]:
        md_rows.append(f"| {student['id']} | {student['studytime']} | {student['G3']} |")
    
    markdown = f"""# {data['title']}

{data['description']}

## Question

{data['question']}

## Data

{chr(10).join(md_rows)}

## Hint

{data['hint']}

## Answer

**{data['answer_id']}**

{data['explanation']}

---

**Statistics:**
- Total students: {data['stats']['total_students']}
- Dataset correlation (study time vs grade): {data['stats']['correlation']}
- Outlier z-score: {data['stats']['outlier_z_score']}
"""

    with open("challenge.md", "w", encoding="utf-8") as dest:
        dest.write(markdown)

    print("challenge.html written")
    print("challenge.md written")


if __name__ == "__main__":
    render()