import os
from flask import Flask, render_template, request
from markupsafe import Markup

app = Flask(__name__)

# Simple function to run LLM
def run_llm_prompt(prompt_text):
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        from groq import Groq
        
        key = os.getenv("GROQ_API_KEY")
        client = Groq(api_key=key)
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt_text,
                }
            ],
            model="llama-3.1-8b-instant",
        )
        
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['GET', 'POST'])
def generate():
    if request.method == 'GET':
        return render_template('generate.html')
    
    topic = request.form.get('topic')
    prompt_text = f"Generate 3 simple, direct questions about {topic}. Each question should be one sentence and easy to understand. No code blocks, no formatting, just plain questions. Example format:\n1. What is...?\n2. How does...?\n3. Why is...?"
    assignment = run_llm_prompt(prompt_text)
    return render_template('generate.html', assignment=assignment)

@app.route('/evaluate', methods=['GET', 'POST'])
def evaluate():
    if request.method == 'GET':
        return render_template('evaluate.html')
        
    answer = request.form.get('answer')
    prompt_text = f"""You are an expert teacher. Evaluate the following student answer for correctness, completeness, and clarity. 
Provide a score out of 10 and brief feedback.
Also predict whether the answer is AI-generated or human-written and justify your prediction.

Student Answer: {answer}

Provide your evaluation in this format:
Score: X/10
Feedback: [your feedback]  
AI-generated: Yes/No - [justification]"""
    
    result = run_llm_prompt(prompt_text)
    return render_template('evaluate.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
