from flask import Flask, render_template, request, redirect, url_for, flash
from core.service import MessageService
from infrastructure.repository import FileRepository
from core.model import Message

app = Flask(__name__)
app.secret_key = 'supersecretkey' 

repo = FileRepository()
service = MessageService(repo)

@app.route('/')
def index():
    messages = service.get_all_messages()
    messages.sort(key=lambda x: x.scheduled_time)
    return render_template('index.html', messages=messages)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        content = request.form['content']
        recipients_str = request.form['recipients']
        scheduled_time = request.form['scheduled_time']
        
        if not content or not recipients_str or not scheduled_time:
            flash("Todos os campos são obrigatórios.", "error")
            return redirect(url_for('create'))
            
        recipients = [r.strip() for r in recipients_str.split(',') if r.strip()]
 
        scheduled_time = scheduled_time.replace("T", " ")
        
        service.schedule_message(content, recipients, scheduled_time)
        flash("Mensagem agendada com sucesso!", "success")
        return redirect(url_for('index'))
        
    return render_template('create.html')

@app.route('/delete/<message_id>')
def delete(message_id):
    service.delete_message(message_id)
    flash("Mensagem removida.", "info")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
