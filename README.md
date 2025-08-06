# 🧠 MindCode - AI-Powered Coding Assistant

**MindCode** is an intelligent coding assistant that predicts your next code based on context, patterns, and behavior. It features a **dedicated sidebar** in Cursor/VS Code that shows clickable suggestions you can instantly insert at your cursor position.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![VS Code](https://img.shields.io/badge/VS%20Code-1.60%2B-orange)
![Cursor](https://img.shields.io/badge/Cursor-Compatible-purple)

## ✨ Features

- **🎯 Smart Context Analysis** - Analyzes your code, comments, and typing patterns
- **📱 Sidebar Panel** - Dedicated MindCode panel with organized suggestions
- **👆 Click-to-Insert** - One-click code insertion at cursor position
- **🧠 Pattern Learning** - Learns from your coding habits and preferences
- **🔥 Real-time Predictions** - Triggers suggestions on typing pauses
- **📊 Confidence Scoring** - Shows prediction confidence (🔥 85%+, ⭐ 60%+, 💡 40%+)
- **🌐 Multi-Language** - JavaScript, TypeScript, Python, Java, C#, Go, Rust

## 🚀 Quick Start

### Prerequisites
- **Cursor** or **VS Code** (version 1.60 or higher)
- **Python 3.7+** (for enhanced AI predictions)
- **Node.js 16+** (for development)

### Installation

#### Method 1: Install from VSIX (Recommended)
1. **Download** the latest `mindcode-cursor-1.0.0.vsix` from [Releases](../../releases)
2. **Open Cursor/VS Code**
3. **Press** `Ctrl+Shift+P` (Command Palette)
4. **Type:** "Extensions: Install from VSIX"
5. **Select** the downloaded `.vsix` file
6. **Restart** Cursor/VS Code

#### Method 2: Manual Installation
1. **Clone this repository:**
   ```bash
   git clone https://github.com/your-username/MindCode-Cursor.git
   cd MindCode-Cursor
   ```

2. **Install dependencies:**
   ```bash
   npm install
   pip install -r requirements.txt
   ```

3. **Compile the extension:**
   ```bash
   npm run compile
   ```

4. **Package the extension:**
   ```bash
   npx vsce package
   ```

5. **Install in Cursor/VS Code:**
   - Open Extensions panel (`Ctrl+Shift+X`)
   - Click `...` → "Install from VSIX"
   - Select the generated `.vsix` file

## 🎮 How to Use

### 1. **Activate MindCode**
- Look for the **🧠 MindCode** icon in the Activity Bar (left sidebar)
- Click it to open the MindCode panel

### 2. **Get Suggestions**
- **Automatic:** Start typing, then pause for 2-3 seconds
- **Manual:** Press `Ctrl+Shift+M` or use Command Palette → "MindCode: Predict Next Code"

### 3. **Use the Sidebar**
```
🧠 MindCode
├── Code Suggestions
│   ├── 🔥 Add error handling (85%)
│   │   ├── 📝 Preview Code
│   │   ├── ✨ Insert Code
│   │   └── 📚 Learn Pattern
│   ├── ⭐ Write unit tests (80%)
│   └── 💡 Add documentation (65%)
└── Learned Patterns
    ├── 🎯 Always adds error handling
    └── 🎯 Writes tests after functions
```

### 4. **Insert Code**
- **Click** ✨ **"Insert Code"** in the sidebar
- Code appears instantly at your cursor position
- Cursor moves to the end of inserted code

## ⚙️ Configuration

Open **Settings** (`Ctrl+,`) and search for "mindcode":

```json
{
  "mindcode.enabled": true,
  "mindcode.autoPredict": true,
  "mindcode.typingPauseDelay": 2000,
  "mindcode.confidenceThreshold": 0.6,
  "mindcode.maxSuggestions": 3,
  "mindcode.useNotificationSuggestions": false,
  "mindcode.showInlineHints": true,
  "mindcode.learningEnabled": true,
  "mindcode.useBackend": true,
  "mindcode.backendUrl": "http://localhost:5000"
}
```

### Key Settings:
- **`autoPredict`** - Auto-trigger on typing pause
- **`typingPauseDelay`** - Delay before prediction (milliseconds)
- **`confidenceThreshold`** - Minimum confidence to show suggestions
- **`useNotificationSuggestions`** - Use notifications instead of sidebar
- **`useBackend`** - Enable enhanced AI predictions

## 🔧 Backend Setup (Optional but Recommended)

For enhanced AI predictions, run the Python backend:

### 1. **Install Python Dependencies**
```bash
pip install -r requirements.txt
```

### 2. **Start Backend Server**
```bash
python mindcode_web.py
```

### 3. **Verify Connection**
- Open browser: http://localhost:5000
- Or use Command Palette → "MindCode: Check Backend Status"

## 🎯 Usage Examples

### Example 1: Function with Error Handling
```javascript
function getUserData(userId) {
    // 🧠 Pause typing here...
    // MindCode suggests: "Add null validation" (90%)
    // Click ✨ Insert Code →
    
    if (!userId) {
        throw new Error('userId is required');
    }
    // ↑ Code inserted automatically!
}
```

### Example 2: Comment-Based Suggestions
```javascript
// TODO: need error handling
// 🧠 Pause here...
// MindCode suggests: "Add try-catch block" (85%)
```

### Example 3: Test Generation
```javascript
function calculateTotal(items) {
    return items.reduce((sum, item) => sum + item.price, 0);
}

// 🧠 Pause after function...
// MindCode suggests: "Write unit tests" (80%)
```

## 🎨 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+M` | Predict Next Code |
| `Ctrl+Alt+M` | Show All Suggestions |
| `Ctrl+Shift+L` | Learn from Current Pattern |
| `Ctrl+Shift+H` | Clear Learning History |

## 📁 Project Structure

```
MindCode-Cursor/
├── 📦 Extension Core
│   ├── src/
│   │   ├── extension.ts          # Main extension entry
│   │   ├── sidebarProvider.ts    # Sidebar panel logic
│   │   ├── suggestionProvider.ts # Suggestion display
│   │   ├── codePredictor.ts      # AI prediction engine
│   │   ├── contextAnalyzer.ts    # Context analysis
│   │   └── patternLearner.ts     # Pattern learning
│   └── package.json              # Extension manifest
├── 🐍 Python Backend
│   ├── mindcode.py               # Core AI engine
│   ├── mindcode_cli.py           # Command line interface
│   ├── mindcode_web.py           # Web server
│   └── requirements.txt          # Python dependencies
├── 📚 Documentation
│   ├── README.md                 # This file
│   └── INSTALLATION.md           # Detailed setup guide
└── 🎮 Demo Files
    ├── test-mindcode.js          # Test file for trying features
    └── demo-notification.js      # Demo examples
```

## 🐛 Troubleshooting

### **MindCode Sidebar Not Visible**
1. Click the **🧠 MindCode** icon in Activity Bar
2. Check `mindcode.enabled: true` in settings
3. Restart Cursor/VS Code

### **No Suggestions Appearing**
1. Make sure `mindcode.autoPredict: true`
2. Try manual trigger: `Ctrl+Shift+M`
3. Check `mindcode.confidenceThreshold` (lower = more suggestions)
4. Verify file type is supported (JS, TS, Python, etc.)

### **Backend Connection Issues**
1. Run: `python mindcode_web.py`
2. Check: http://localhost:5000
3. Verify `mindcode.backendUrl` setting
4. Check firewall/antivirus settings

### **Extension Not Loading**
1. Check Cursor/VS Code version (1.60+)
2. Reinstall extension from VSIX
3. Clear extension cache
4. Check Console for errors (`F12` → Console)

## 💡 Tips for Better Predictions

1. **Be Consistent** - Use consistent naming and coding patterns
2. **Add Comments** - Use TODO, FIXME, or descriptive comments
3. **Pause Typing** - Give MindCode time to analyze (2-3 seconds)
4. **Accept Good Suggestions** - Click ✨ to help MindCode learn
5. **Use Patterns** - Let MindCode learn your habits over time

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b amazing-feature`
3. **Commit** changes: `git commit -m 'Add amazing feature'`
4. **Push** to branch: `git push origin amazing-feature`
5. **Submit** a Pull Request

## 📄 License

This project is licensed under the **MIT License** - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Cursor Team** - For the amazing editor
- **VS Code API** - For extension capabilities
- **OpenAI** - For AI inspiration
- **Community** - For feedback and ideas

## 📞 Support

- **Issues:** [GitHub Issues](../../issues)
- **Discussions:** [GitHub Discussions](../../discussions)
- **Email:** support@mindcode.dev

---

**🎉 Ready to experience mind-reading code assistance?** Install MindCode and let AI predict your next move! 🧠✨ 