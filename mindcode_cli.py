#!/usr/bin/env python3
"""
MindCode CLI - Command line interface for intelligent coding predictions
"""

import argparse
import json
import sys
from pathlib import Path
from mindcode import MindCode, DevContext
import os


class MindCodeCLI:
    def __init__(self):
        self.mindcode = MindCode()
        self.config_file = Path.home() / '.mindcode_config.json'
        self.load_config()
    
    def load_config(self):
        """Load user configuration from file"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
            except Exception:
                self.config = {}
        else:
            self.config = {}
    
    def save_config(self):
        """Save user configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save config: {e}")
    
    def predict_from_args(self, args):
        """Make prediction based on command line arguments"""
        context = DevContext(
            current_file=args.current_file or '',
            last_edited_function=args.function or '',
            hovered_file=args.hovered_file or '',
            hover_duration=args.hover_duration or 0,
            typing_pause_duration=args.typing_pause or 0,
            recent_comment=args.comment or '',
            recent_edits=args.recent_edits or [],
            behavior_patterns=args.patterns or []
        )
        
        prediction = self.mindcode.analyze_context(context)
        return prediction
    
    def interactive_mode(self):
        """Run MindCode in interactive mode"""
        print("🧠 MindCode - Interactive Mode")
        print("=" * 50)
        print("Enter your development context (press Enter to skip):")
        print()
        
        current_file = input("Current file: ").strip()
        last_function = input("Last edited function: ").strip()
        hovered_file = input("Hovered file: ").strip()
        
        hover_duration = 0
        if hovered_file:
            try:
                hover_duration = float(input("Hover duration (seconds): ") or "0")
            except ValueError:
                hover_duration = 0
        
        try:
            typing_pause = float(input("Typing pause duration (seconds): ") or "0")
        except ValueError:
            typing_pause = 0
        
        recent_comment = input("Recent comment: ").strip()
        
        print("\nRecent edits (one per line, empty line to finish):")
        recent_edits = []
        while True:
            edit = input().strip()
            if not edit:
                break
            recent_edits.append(edit)
        
        print("\nBehavior patterns (one per line, empty line to finish):")
        patterns = []
        while True:
            pattern = input().strip()
            if not pattern:
                break
            patterns.append(pattern)
        
        context = DevContext(
            current_file=current_file,
            last_edited_function=last_function,
            hovered_file=hovered_file,
            hover_duration=hover_duration,
            typing_pause_duration=typing_pause,
            recent_comment=recent_comment,
            recent_edits=recent_edits,
            behavior_patterns=patterns
        )
        
        prediction = self.mindcode.analyze_context(context)
        self.display_prediction(prediction)
    
    def display_prediction(self, prediction):
        """Display prediction results in a formatted way"""
        print("\n" + "=" * 60)
        print("🎯 MINDCODE PREDICTION")
        print("=" * 60)
        
        print(f"\n💭 Intent: {prediction.intent}")
        print(f"🎯 Confidence: {prediction.confidence:.1%}")
        
        print("\n💡 Suggested Next Actions:")
        for i, suggestion in enumerate(prediction.suggestions, 1):
            print(f"  {i}. {suggestion}")
        
        if prediction.reasoning:
            print(f"\n🔍 Reasoning: {prediction.reasoning}")
        
        print("\n" + "=" * 60)
    
    def quick_predict(self, file_name, function_name=None):
        """Quick prediction based on minimal input"""
        context = DevContext(
            current_file=file_name,
            last_edited_function=function_name or '',
            behavior_patterns=self.config.get('default_patterns', [])
        )
        
        prediction = self.mindcode.analyze_context(context)
        return prediction
    
    def set_default_patterns(self, patterns):
        """Set default behavior patterns for the user"""
        self.config['default_patterns'] = patterns
        self.save_config()
        print(f"✅ Set {len(patterns)} default behavior patterns")
    
    def show_help(self):
        """Show helpful usage examples"""
        help_text = """
🧠 MindCode - Intelligent Coding Assistant

USAGE EXAMPLES:

1. Quick prediction:
   mindcode_cli.py predict -f "user.js" -fn "getUserData"

2. Detailed prediction:
   mindcode_cli.py predict -f "user.js" -fn "getUserData" \\
     --hovered-file "auth.js" --hover-duration 8 \\
     --comment "// need to handle null case"

3. Interactive mode:
   mindcode_cli.py interactive

4. Set default patterns:
   mindcode_cli.py set-patterns \\
     "Writes tests after functions" \\
     "Always adds error handling"

5. Watch file for changes (requires watchdog):
   mindcode_cli.py watch --file "src/user.js"

CONFIGURATION:
   Config file: ~/.mindcode_config.json
   
TIPS:
   - Use quotes for multi-word arguments
   - The more context you provide, the better the predictions
   - Set default patterns to improve predictions over time
        """
        print(help_text)


def main():
    cli = MindCodeCLI()
    
    parser = argparse.ArgumentParser(
        description="MindCode - Intelligent coding assistant that predicts your next actions",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Predict command
    predict_parser = subparsers.add_parser('predict', help='Make a prediction')
    predict_parser.add_argument('-f', '--current-file', help='Current file being edited')
    predict_parser.add_argument('-fn', '--function', help='Last edited function')
    predict_parser.add_argument('-hf', '--hovered-file', help='File being hovered over')
    predict_parser.add_argument('-hd', '--hover-duration', type=float, help='Hover duration in seconds')
    predict_parser.add_argument('-tp', '--typing-pause', type=float, help='Typing pause duration in seconds')
    predict_parser.add_argument('-c', '--comment', help='Recent comment added')
    predict_parser.add_argument('-e', '--recent-edits', nargs='*', help='Recent edits made')
    predict_parser.add_argument('-p', '--patterns', nargs='*', help='Behavior patterns')
    predict_parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    # Interactive command
    subparsers.add_parser('interactive', help='Run in interactive mode')
    
    # Quick command
    quick_parser = subparsers.add_parser('quick', help='Quick prediction with minimal input')
    quick_parser.add_argument('file', help='Current file')
    quick_parser.add_argument('function', nargs='?', help='Function name')
    
    # Set patterns command
    patterns_parser = subparsers.add_parser('set-patterns', help='Set default behavior patterns')
    patterns_parser.add_argument('patterns', nargs='+', help='Behavior patterns to set as default')
    
    # Help command
    subparsers.add_parser('help', help='Show detailed help and examples')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        if args.command == 'predict':
            prediction = cli.predict_from_args(args)
            if args.json:
                result = {
                    'intent': prediction.intent,
                    'confidence': prediction.confidence,
                    'suggestions': prediction.suggestions,
                    'reasoning': prediction.reasoning
                }
                print(json.dumps(result, indent=2))
            else:
                cli.display_prediction(prediction)
        
        elif args.command == 'interactive':
            cli.interactive_mode()
        
        elif args.command == 'quick':
            prediction = cli.quick_predict(args.file, args.function)
            cli.display_prediction(prediction)
        
        elif args.command == 'set-patterns':
            cli.set_default_patterns(args.patterns)
        
        elif args.command == 'help':
            cli.show_help()
    
    except KeyboardInterrupt:
        print("\n\n👋 MindCode session ended.")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 