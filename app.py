from app import create_app

app = create_app()

if __name__ == '__main__':
    print("StudyFlow Smart Student Study Planner starting...")
    print("Open http://127.0.0.1:5000 in your web browser.")
    app.run(debug=True, host='127.0.0.1', port=5000)
