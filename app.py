import os
from flask import Flask,render_template, request 
from markupsafe import Markup
from groq import Groq
from langchain.chains import ConversationChain 
from langchain.chains.conversation.memory import ConversationBufferMemory
from langchain.groq import ChatGroq # type: ignore
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv # type: ignore
load_dotenv()

app = Flask(__name__)

key = os.getenv("GROQ_API_KEY")
chat_groq = ChatGroq(api_key=key, model = 'llama-3.3-70b-versatile')

memory = ConversationBufferMemory(k=5)
conversation = ConversationChain(
    llm=chat_groq,
    memory=memory
)

@app.route('/')
def index():
    return render_template('index.html')

def home():
    return render_template('index.html')
@app.route('/generate',methods=['GET','POST'])
def generate():
    assignment = ""
    if request.method == 'POST':
        topic = request.form.get('topic')
        prompt = PromptTemplate(
            input_variables=["topic"],
            template="Generate a short 3 question assignment on the topic: {topic}"
        )
        raw_assignment = conversation.run(prompt.format(topic=topic))
        assignment = Markup(raw_assignment.replace("\n", "<br>"))
    return render_template('index.html', assignment=assignment)

@app.route('/evaluate',methods=['GET','POST'])
def evaluate():
    result = {}
    if request.method == 'POST':
        answer = request.form.get('answer')
        evaluation_prompt = PromptTemplate(
            input_variables=["answer"],
            template=""" 
            You are an expert teacher. Evaluate the following student answer for correctness, completeness, and clarity. Provide a score out of 10 and a brief explanation for the score.
            Student Answer: {answer}
            Provide your evaluation in the following format:
            1. Score: <score out of 10>
            2. Provide a very short constructive feedback on how to improve the answer.
            3. Predict whether the answer is AI-generated or human-written and justify your prediction.
            Be very strict in while veryfing the AI-generated or human-written part.{{
                "feedback": "...",
                "scpre": "...",
                "ai_generated": "Yes/No"
            }}



            """
        )
        result = Markup(raw_result.replace("\n", "<br>"))
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)