import re
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class ActivityType(Enum):
    FILE_EDIT = "file_edit"
    FILE_HOVER = "file_hover"
    TYPING_PAUSE = "typing_pause"
    COMMENT_ADDED = "comment_added"
    FUNCTION_CREATED = "function_created"
    TEST_WRITTEN = "test_written"
    IMPORT_ADDED = "import_added"


@dataclass
class DeveloperActivity:
    """Represents a single developer activity event"""
    activity_type: ActivityType
    file_path: str
    content: str
    timestamp: float
    metadata: Dict = None


@dataclass
class DevContext:
    """Current developer context and state"""
    current_file: str
    last_edited_function: str = ""
    hovered_file: str = ""
    hover_duration: float = 0
    typing_pause_duration: float = 0
    recent_comment: str = ""
    recent_edits: List[str] = None
    behavior_patterns: List[str] = None
    
    def __post_init__(self):
        if self.recent_edits is None:
            self.recent_edits = []
        if self.behavior_patterns is None:
            self.behavior_patterns = []


@dataclass
class Prediction:
    """Represents a predicted developer intent and suggestions"""
    intent: str
    confidence: float
    suggestions: List[str]
    reasoning: str


class MindCode:
    """Intelligent coding assistant that predicts developer next actions"""
    
    def __init__(self):
        self.activity_history: List[DeveloperActivity] = []
        self.pattern_rules = self._initialize_pattern_rules()
        self.intent_keywords = self._initialize_intent_keywords()
    
    def _initialize_pattern_rules(self) -> Dict:
        """Initialize behavioral pattern recognition rules"""
        return {
            "test_after_function": {
                "pattern": ["function_created", "typing_pause"],
                "intent": "write_tests",
                "confidence": 0.85
            },
            "error_handling": {
                "keywords": ["null", "error", "exception", "try", "catch"],
                "intent": "add_error_handling",
                "confidence": 0.8
            },
            "authentication_integration": {
                "files": ["auth", "login", "user", "session"],
                "intent": "integrate_auth",
                "confidence": 0.75
            },
            "refactoring": {
                "keywords": ["refactor", "cleanup", "optimize", "improve"],
                "intent": "refactor_code",
                "confidence": 0.7
            },
            "documentation": {
                "keywords": ["doc", "comment", "readme", "explain"],
                "intent": "add_documentation",
                "confidence": 0.65
            }
        }
    
    def _initialize_intent_keywords(self) -> Dict:
        """Initialize intent detection keywords"""
        return {
            "testing": ["test", "spec", "assert", "expect", "mock"],
            "error_handling": ["null", "undefined", "error", "exception", "validation"],
            "authentication": ["auth", "login", "user", "token", "session", "permission"],
            "database": ["db", "query", "schema", "model", "database"],
            "api": ["api", "endpoint", "route", "request", "response"],
            "ui": ["component", "render", "style", "layout", "interface"]
        }
    
    def analyze_context(self, context: DevContext) -> Prediction:
        """Analyze developer context and predict next actions"""
        intent_scores = {}
        reasoning_parts = []
        
        # Analyze recent comment for intent clues
        if context.recent_comment:
            intent_scores.update(self._analyze_comment(context.recent_comment))
            reasoning_parts.append(f"Recent comment indicates: {context.recent_comment}")
        
        # Analyze file hover behavior
        if context.hovered_file and context.hover_duration > 5:
            intent_scores.update(self._analyze_file_hover(context.hovered_file, context.hover_duration))
            reasoning_parts.append(f"Extended hover on {context.hovered_file} ({context.hover_duration}s)")
        
        # Analyze behavioral patterns
        for pattern in context.behavior_patterns:
            intent_scores.update(self._analyze_behavior_pattern(pattern, context))
            reasoning_parts.append(f"Behavior pattern: {pattern}")
        
        # Analyze typing pause (indicates planning/decision making)
        if context.typing_pause_duration > 10:
            intent_scores["planning_phase"] = 0.6
            reasoning_parts.append(f"Typing pause ({context.typing_pause_duration}s) suggests planning")
        
        # Determine primary intent
        primary_intent = max(intent_scores.items(), key=lambda x: x[1]) if intent_scores else ("general_development", 0.5)
        
        # Generate suggestions based on intent
        suggestions = self._generate_suggestions(primary_intent[0], context)
        
        return Prediction(
            intent=self._format_intent(primary_intent[0]),
            confidence=primary_intent[1],
            suggestions=suggestions,
            reasoning=" | ".join(reasoning_parts) or "General development flow analysis"
        )
    
    def _analyze_comment(self, comment: str) -> Dict[str, float]:
        """Analyze comment content for intent signals"""
        scores = {}
        comment_lower = comment.lower()
        
        for intent, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in comment_lower:
                    scores[intent] = scores.get(intent, 0) + 0.3
        
        # Special patterns
        if any(word in comment_lower for word in ["todo", "fixme", "hack"]):
            scores["code_improvement"] = 0.7
        
        if any(word in comment_lower for word in ["need to", "should", "must"]):
            scores["immediate_action"] = 0.6
        
        return scores
    
    def _analyze_file_hover(self, file_path: str, duration: float) -> Dict[str, float]:
        """Analyze file hover behavior for intent signals"""
        scores = {}
        file_lower = file_path.lower()
        
        # Duration indicates interest level
        interest_multiplier = min(duration / 10, 1.5)
        
        for intent, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in file_lower:
                    scores[intent] = 0.4 * interest_multiplier
        
        # File type specific intents
        if any(ext in file_lower for ext in [".test.", ".spec.", "_test"]):
            scores["testing"] = 0.8 * interest_multiplier
        
        if any(word in file_lower for word in ["auth", "login", "user"]):
            scores["authentication"] = 0.7 * interest_multiplier
        
        return scores
    
    def _analyze_behavior_pattern(self, pattern: str, context: DevContext) -> Dict[str, float]:
        """Analyze known behavior patterns"""
        scores = {}
        pattern_lower = pattern.lower()
        
        if "test" in pattern_lower and "function" in pattern_lower:
            if context.last_edited_function:
                scores["testing"] = 0.85
        
        if "refactor" in pattern_lower or "cleanup" in pattern_lower:
            scores["code_improvement"] = 0.75
        
        if "document" in pattern_lower:
            scores["documentation"] = 0.7
        
        return scores
    
    def _generate_suggestions(self, intent: str, context: DevContext) -> List[str]:
        """Generate specific suggestions based on predicted intent"""
        suggestions = []
        
        if intent == "testing":
            suggestions = [
                f"Write unit tests for {context.last_edited_function}() function",
                "Add test cases for edge cases (null, empty, invalid input)",
                "Create integration tests for the complete user flow"
            ]
        
        elif intent == "error_handling":
            suggestions = [
                f"Add null/undefined checks to {context.last_edited_function}()",
                "Implement try-catch blocks for async operations",
                "Add input validation and error messages"
            ]
        
        elif intent == "authentication":
            suggestions = [
                f"Add authentication checks to {context.last_edited_function}()",
                f"Import auth utilities from {context.hovered_file}",
                "Implement user permission validation"
            ]
        
        elif intent == "code_improvement":
            suggestions = [
                "Extract reusable functions from repeated code",
                "Add JSDoc comments for better documentation",
                "Optimize database queries or API calls"
            ]
        
        elif intent == "api":
            suggestions = [
                "Create API endpoint for the new function",
                "Add request/response validation schemas",
                "Implement proper HTTP status codes and error handling"
            ]
        
        else:  # general_development
            suggestions = [
                "Add error handling for edge cases",
                "Write tests for the new functionality",
                "Review and optimize the current implementation"
            ]
        
        return suggestions[:3]  # Limit to 3 suggestions
    
    def _format_intent(self, intent: str) -> str:
        """Format intent for user-friendly display"""
        intent_map = {
            "testing": "preparing to write tests for the new functionality",
            "error_handling": "planning to add robust error handling and validation",
            "authentication": "considering authentication integration or user management",
            "code_improvement": "looking to refactor or improve code quality",
            "api": "planning to create or modify API endpoints",
            "documentation": "preparing to add documentation or comments",
            "general_development": "continuing general development workflow"
        }
        
        return intent_map.get(intent, f"working on {intent.replace('_', ' ')}")
    
    def predict_next_action(self, context: DevContext) -> str:
        """Main method to predict developer's next action"""
        prediction = self.analyze_context(context)
        
        response = f"**Intent:** {prediction.intent}\n\n"
        response += "**Suggestions:**\n"
        
        for i, suggestion in enumerate(prediction.suggestions, 1):
            response += f"- **{suggestion}**\n"
        
        if prediction.confidence < 0.6:
            response += f"\n*Confidence: {prediction.confidence:.0%} - Consider providing more context for better predictions*"
        
        return response
    
    def add_activity(self, activity: DeveloperActivity):
        """Add new developer activity to history"""
        self.activity_history.append(activity)
        
        # Keep only recent activities (last 50)
        if len(self.activity_history) > 50:
            self.activity_history = self.activity_history[-50:]


def create_mindcode_session(current_file: str, **kwargs) -> str:
    """Convenience function to create a MindCode session and get predictions"""
    mindcode = MindCode()
    
    context = DevContext(
        current_file=current_file,
        last_edited_function=kwargs.get('last_edited_function', ''),
        hovered_file=kwargs.get('hovered_file', ''),
        hover_duration=kwargs.get('hover_duration', 0),
        typing_pause_duration=kwargs.get('typing_pause_duration', 0),
        recent_comment=kwargs.get('recent_comment', ''),
        recent_edits=kwargs.get('recent_edits', []),
        behavior_patterns=kwargs.get('behavior_patterns', [])
    )
    
    return mindcode.predict_next_action(context)


if __name__ == "__main__":
    # Example usage
    result = create_mindcode_session(
        current_file="current_file.js",
        last_edited_function="getUserData",
        hovered_file="auth.js",
        hover_duration=8.0,
        typing_pause_duration=15.0,
        recent_comment="// need to handle null case",
        recent_edits=["Added user schema and input form"],
        behavior_patterns=["Frequently writes tests after creating new functions"]
    )
    
    print("🧠 MindCode Analysis:")
    print("=" * 50)
    print(result) 