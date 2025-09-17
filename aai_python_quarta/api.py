# python -m venv venv
# source venv/bin/activate
# pip install Flask
from flask import Flask, request, jsonify


app = Flask(__name__)


tasks = [
    {
        'id': 1,
        'description': 'Go to school',
        'is_completed': False
    },
    {
        'id': 2,
        'description': 'Go to work',
        'is_completed': True
    },
    {
        'id': 3,
        'description': 'Buy groceries',
        'is_completed': False
    }
]
# registra qual o id atual
next_task_id = 4


# Exe.: curl -Method GET http://1227.0.0.1:5000/tasks
@app.route('/tasks', methods=['GET'])
def get_all_tasks():
    # jsonify converts our list of tasks into a format that browsers can easily understand (JSON).
    return jsonify({'tasks': tasks})

# Exe.: curl -Method GET http://127.0.0.1:5000/tasks/1
@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):

    for task in tasks:
        if task['id'] == task_id:
            return jsonify({'task': task})
    #  retorna erro se não achar a task ao fim do loop
    return jsonify({'error': 'Task not found'}), 404

# Exe.: curl -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"description":"Read a book"}' http://127.0.0.1:5000/tasks
@app.route('/tasks', methods=['POST'])
def create_task():
    global next_task_id
    # recebe os dados do usuario na request, espera q esteja em JSON
    new_task_data = request.get_json()

    # cria um dicionario, no mesmo modelo da base de exemplo
    new_task = {
        'id': next_task_id,
        'description': new_task_data['description'],
        'is_completed': False
    }
    
    tasks.append(new_task)
    
    # aumenta o contador de id a cada tarefa adicioada
    next_task_id += 1

    return jsonify({'task': new_task}), 201

# Exe.: curl -Method PUT -Headers @{"Content-Type"="application/json"} -Body '{"is_completed":true}' http://127.0.0.1:5000/tasks/3
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    task = next((task for task in tasks if task['id'] == id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    update_data = request.get_json()
    if 'description' in update_data:
        task['description'] = update_data['description']
    if 'is_completed' in update_data:
        task['is_completed'] = update_data['is_completed']
    return jsonify(task)

# Exe.: curl -Method DELETE http://127.0.0.1:5000/tasks/2
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    global tasks
    task = next((task for task in tasks if task['id'] == id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    tasks = [t for t in tasks if t['id'] != id]
    return jsonify({"message": "Task deleted successfully"}), 200

if __name__ == '__main__':
         app.run(debug=True)