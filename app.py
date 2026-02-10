from flask import Flask, render_template, request
import os
from cartoon import apply_style

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads/'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files.get('image')
        style = request.form.get('style', 'classic')
        
        # Capture sliders (defaults to 9 and 300)
        thickness = int(request.form.get('thickness', 9))
        smoothness = int(request.form.get('smoothness', 300))
        
        if file and file.filename != '':
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], 'input.jpg')
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'output.jpg')
            file.save(input_path)
            
            success = apply_style(input_path, output_path, style, thickness, smoothness)
            if success:
                return render_template('index.html', processed=True)
    
    return render_template('index.html', processed=False)

if __name__ == '__main__':
    app.run(debug=True, port=5005)