from flask import Flask, request, jsonify
from kami_skills import KamilaSkills
from datetime import datetime
import os

app = Flask(__name__)
skills = KamilaSkills()

@app.route('/ask', methods=['POST'])
def ask_kamila():
    data = request.json
    instruction = data.get('instruction')
    
    if not instruction:
        return jsonify({"error": "No instruction provided"}), 400

    if instruction.startswith("[CLAWDBOT_TASK]"):
        task_content = instruction.replace("[CLAWDBOT_TASK]", "").strip()
        print(f"📁 CLAWDBOT TASK RECEIVED: {task_content}")
        
        # Escreve na 'Caixa de Entrada' do Clawdbot (Interface/CLAW_INBOX.md)
        inbox_path = os.path.join(os.path.dirname(__file__), '..', 'Interface', 'CLAW_INBOX.md')
        
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(inbox_path, "a", encoding="utf-8") as f:
                f.write(f"- [ ] {timestamp}: {task_content}\n")
            return jsonify({"response": f"Tarefa arquivada no Clawdbot: {task_content}"})
        except Exception as e:
            print(f"Erro ao salvar tarefa: {e}")
            return jsonify({"error": str(e)}), 500

    print(f"Received instruction: {instruction}")
    response = skills.perform_action(instruction)
    
    return jsonify({"response": response})

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "Kamila Bridge Online"}), 200

if __name__ == '__main__':
    # Run on port 5001 to avoid conflict with other services
    app.run(port=5001, debug=True)
