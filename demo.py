#!/usr/bin/env python3
"""
MindCode Demo - Showcase the intelligent coding assistant capabilities
"""

from mindcode import MindCode, DevContext
import time
import os
import sys


def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"🧠 {title}")
    print("=" * 70)


def print_scenario(scenario_name, description):
    """Print scenario information"""
    print(f"\n📋 Scenario: {scenario_name}")
    print(f"Description: {description}")
    print("-" * 50)


def display_prediction(prediction, context):
    """Display prediction with context"""
    print(f"📁 Current file: {context.current_file}")
    if context.last_edited_function:
        print(f"⚡ Last function: {context.last_edited_function}")
    if context.hovered_file:
        print(f"👀 Hovered file: {context.hovered_file} ({context.hover_duration}s)")
    if context.recent_comment:
        print(f"💬 Recent comment: {context.recent_comment}")
    
    print(f"\n🎯 Predicted Intent: {prediction.intent}")
    print(f"📊 Confidence: {prediction.confidence:.1%}")
    
    print("\n💡 Suggestions:")
    for i, suggestion in enumerate(prediction.suggestions, 1):
        print(f"  {i}. {suggestion}")
    
    if prediction.reasoning:
        print(f"\n🔍 Reasoning: {prediction.reasoning}")


def run_demo():
    """Run the MindCode demonstration"""
    mindcode = MindCode()
    
    print_header("MindCode Demo - Intelligent Coding Assistant")
    print("Welcome to MindCode! Let's see how it predicts developer intent...")
    
    scenarios = [
        {
            "name": "New Function Needs Testing",
            "description": "Developer just created a function and has a pattern of writing tests",
            "context": DevContext(
                current_file="user_service.js",
                last_edited_function="getUserData",
                typing_pause_duration=12.0,
                recent_edits=["Created getUserData function", "Added input validation"],
                behavior_patterns=["Frequently writes tests after creating new functions"]
            )
        },
        {
            "name": "Error Handling Needed",
            "description": "Developer added a comment about null handling and is paused",
            "context": DevContext(
                current_file="api_client.py",
                last_edited_function="fetch_user_profile",
                recent_comment="// TODO: need to handle null case",
                typing_pause_duration=15.0,
                recent_edits=["Added API endpoint call"]
            )
        },
        {
            "name": "Authentication Integration",
            "description": "Developer is hovering over auth file while working on user functions",
            "context": DevContext(
                current_file="user_dashboard.js",
                last_edited_function="loadUserData",
                hovered_file="auth.js",
                hover_duration=8.0,
                recent_edits=["Added user profile component", "Implemented data fetching"],
                behavior_patterns=["Always adds authentication checks to user-facing features"]
            )
        },
        {
            "name": "Code Refactoring",
            "description": "Developer added TODO about code cleanup and is paused",
            "context": DevContext(
                current_file="utils.js",
                last_edited_function="processUserInput",
                recent_comment="// TODO: this function is getting too complex, needs refactoring",
                typing_pause_duration=20.0,
                recent_edits=["Added new validation logic", "Extended function parameters"],
                behavior_patterns=["Refactors when functions get too complex"]
            )
        },
        {
            "name": "Database Integration",
            "description": "Developer hovering over database file while working on data models",
            "context": DevContext(
                current_file="models/user.py",
                last_edited_function="create_user",
                hovered_file="database.py",
                hover_duration=6.0,
                recent_comment="# Need to add database constraints",
                recent_edits=["Defined User model", "Added field validations"]
            )
        },
        {
            "name": "API Documentation",
            "description": "Developer working on API endpoints with documentation patterns",
            "context": DevContext(
                current_file="api/routes.py",
                last_edited_function="create_user_endpoint",
                recent_edits=["Added new API endpoint", "Implemented request validation"],
                behavior_patterns=["Always documents API endpoints after creation"],
                recent_comment="# Added user creation endpoint"
            )
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        print_scenario(scenario["name"], scenario["description"])
        
        # Simulate thinking time
        print("🤔 Analyzing context...", end="", flush=True)
        for _ in range(3):
            time.sleep(0.5)
            print(".", end="", flush=True)
        print(" Done!")
        
        # Get prediction
        prediction = mindcode.analyze_context(scenario["context"])
        
        # Display results
        display_prediction(prediction, scenario["context"])
        
        if i < len(scenarios):
            input("\n⏳ Press Enter to continue to the next scenario...")
    
    print_header("Demo Complete!")
    print("🎉 MindCode successfully analyzed all scenarios!")
    print("\nKey Features Demonstrated:")
    print("• Context-aware intent prediction")
    print("• Behavior pattern recognition")
    print("• Confidence scoring")
    print("• Actionable suggestions")
    print("• Multi-factor analysis (comments, file hovers, typing pauses)")
    
    print("\n🚀 Ready to integrate MindCode into your development workflow?")
    print("   • Use the CLI: python mindcode_cli.py")
    print("   • Start web interface: python mindcode_web.py")
    print("   • Import in your IDE: from mindcode import MindCode")


def interactive_test():
    """Let users test MindCode interactively"""
    mindcode = MindCode()
    
    print_header("Interactive MindCode Test")
    print("Enter your own development context to see MindCode in action!")
    
    while True:
        print("\n" + "-" * 50)
        current_file = input("Current file (or 'quit' to exit): ").strip()
        
        if current_file.lower() in ['quit', 'exit', 'q']:
            break
        
        last_function = input("Last edited function (optional): ").strip()
        comment = input("Recent comment (optional): ").strip()
        
        context = DevContext(
            current_file=current_file,
            last_edited_function=last_function,
            recent_comment=comment
        )
        
        print("\n🤔 Analyzing your context...")
        prediction = mindcode.analyze_context(context)
        display_prediction(prediction, context)
    
    print("\n👋 Thanks for testing MindCode!")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "interactive":
        interactive_test()
    else:
        run_demo() 