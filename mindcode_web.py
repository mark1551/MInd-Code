from flask import Flask, render_template, request, jsonify
from mindcode import MindCode, DevContext
import json

app = Flask(__name__)
mindcode_instance = MindCode()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict_intent():
    """API endpoint to get MindCode predictions"""
    try:
        data = request.json
        
        context = DevContext(
            current_file=data.get('current_file', ''),
            last_edited_function=data.get('last_edited_function', ''),
            hovered_file=data.get('hovered_file', ''),
            hover_duration=float(data.get('hover_duration', 0)),
            typing_pause_duration=float(data.get('typing_pause_duration', 0)),
            recent_comment=data.get('recent_comment', ''),
            recent_edits=data.get('recent_edits', []),
            behavior_patterns=data.get('behavior_patterns', [])
        )
        
        prediction = mindcode_instance.analyze_context(context)
        
        return jsonify({
            'success': True,
            'intent': prediction.intent,
            'confidence': prediction.confidence,
            'suggestions': prediction.suggestions,
            'reasoning': prediction.reasoning
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/analyze', methods=['POST'])
def analyze_code():
    """API endpoint to analyze code patterns"""
    try:
        data = request.json
        code_content = data.get('code', '')
        file_path = data.get('file_path', '')
        
        # Simple code analysis
        analysis = {
            'functions_found': [],
            'todos_found': [],
            'potential_issues': []
        }
        
        # Find functions
        import re
        function_pattern = r'(?:function\s+(\w+)|(\w+)\s*=\s*(?:\([^)]*\)|[^=])\s*=>|def\s+(\w+))'
        functions = re.findall(function_pattern, code_content)
        analysis['functions_found'] = [f for group in functions for f in group if f]
        
        # Find TODOs
        todo_pattern = r'//\s*(?:TODO|FIXME|HACK|NOTE):\s*(.+)'
        todos = re.findall(todo_pattern, code_content, re.IGNORECASE)
        analysis['todos_found'] = todos
        
        # Find potential issues
        if 'null' in code_content.lower() and 'check' not in code_content.lower():
            analysis['potential_issues'].append('Possible null handling needed')
        
        if 'console.log' in code_content:
            analysis['potential_issues'].append('Debug statements found')
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000) 