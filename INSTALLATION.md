# 🚀 MindCode Installation Guide

This guide will help you install and set up **MindCode** with its **sidebar panel** for intelligent code suggestions.

## 📋 Quick Checklist

Before installing, make sure you have:
- ✅ **Cursor** or **VS Code** (version 1.60+)
- ✅ **Python 3.7+** (for enhanced AI predictions)
- ✅ **Internet connection** (for downloads)

## 🎯 Installation Methods

### Method 1: Install from VSIX (Easiest)

1. **Download the Extension**
   - Download `mindcode-cursor-1.0.0.vsix` from the [Releases page](../../releases)
   - Save it to your desktop or downloads folder

2. **Install in Cursor/VS Code**
   - Open **Cursor** or **VS Code**
   - Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
   - Type: **"Extensions: Install from VSIX"**
   - Click on the command when it appears
   - Browse and select the downloaded `.vsix` file
   - Click **"Install"**

3. **Restart the Editor**
   - Close and reopen Cursor/VS Code
   - Look for the **🧠 MindCode** icon in the Activity Bar (left sidebar)

### Method 2: Manual Installation (For Developers)

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/MindCode-Cursor.git
   cd MindCode-Cursor
   ```

2. **Install Dependencies**
   ```bash
   # Install Node.js dependencies
   npm install
   
   # Install Python dependencies  
   pip install -r requirements.txt
   ```

3. **Build the Extension**
   ```bash
   # Compile TypeScript
   npm run compile
   
   # Package the extension
   npx vsce package
   ```

4. **Install the Generated VSIX**
   - Find the generated `mindcode-cursor-1.0.0.vsix` file
   - Follow steps 2-3 from Method 1 above

## ⚙️ First Time Setup

### 1. **Verify Installation**
After installation, you should see:
- **🧠 MindCode** icon in the Activity Bar (left sidebar)
- **MindCode** commands in Command Palette (`Ctrl+Shift+P`)
- **🧠 MindCode** in the status bar (bottom right)

### 2. **Open the Sidebar**
- Click the **🧠 MindCode** icon in the Activity Bar
- You should see two panels:
  ```
  🧠 MindCode
  ├── Code Suggestions
  │   └── 🧠 Analyzing your code...
  └── Learned Patterns  
      └── 📚 No patterns learned yet
  ```

### 3. **Configure Settings (Optional)**
Open Settings (`Ctrl+,`) and search for "mindcode":

**Recommended Settings:**
```json
{
  "mindcode.enabled": true,
  "mindcode.autoPredict": true,
  "mindcode.typingPauseDelay": 2000,
  "mindcode.confidenceThreshold": 0.6,
  "mindcode.maxSuggestions": 3
}
```

## 🔧 Backend Setup (Optional but Recommended)

For enhanced AI predictions, set up the Python backend:

### 1. **Install Python Dependencies**
```bash
pip install -r requirements.txt
```

### 2. **Start the Backend Server**
```bash
python mindcode_web.py
```

You should see:
```
🧠 MindCode Backend Server
* Running on http://127.0.0.1:5000
* Debug mode: on
```

### 3. **Verify Backend Connection**
- Open browser: http://localhost:5000
- Or use Command Palette → **"MindCode: Check Backend Status"**

## 🧪 Test the Installation

### Test 1: Create a Test File
1. **Create** a new file: `test.js`
2. **Type** the following:
   ```javascript
   function getUserData(userId) {
       // 
   ```
3. **Pause typing** for 2-3 seconds
4. **Check** the MindCode sidebar for suggestions

### Test 2: Manual Trigger
1. **Press** `Ctrl+Shift+M`
2. **Look** for suggestions in the sidebar
3. **Click** ✨ **"Insert Code"** on any suggestion

### Test 3: Sidebar Interaction
1. **Click** the **🧠 MindCode** icon if not visible
2. **Expand** suggestion items in the sidebar
3. **Try** the Preview, Insert, and Learn actions

## 🚨 Troubleshooting

### Problem: Extension Not Visible
**Solution:**
- Check Extensions panel (`Ctrl+Shift+X`)
- Look for "MindCode" in installed extensions
- If not found, reinstall from VSIX
- Restart Cursor/VS Code

### Problem: No Sidebar Icon
**Solution:**
- Right-click the Activity Bar
- Check if "🧠 MindCode" is in the list
- Enable it if disabled
- Try `View` → `Open View` → `MindCode`

### Problem: No Suggestions Appearing
**Solution:**
- Check `mindcode.enabled: true` in settings
- Try manual trigger: `Ctrl+Shift+M`
- Lower `mindcode.confidenceThreshold` to `0.3`
- Make sure file type is supported (JS, TS, Python, etc.)

### Problem: Backend Not Working
**Solution:**
- Check if Python is installed: `python --version`
- Install requirements: `pip install -r requirements.txt`
- Check firewall/antivirus settings
- Try different port in settings

### Problem: Extension Crashes
**Solution:**
- Open Developer Tools: `Help` → `Toggle Developer Tools`
- Check Console for errors
- Disable other extensions temporarily
- Reinstall MindCode extension

## 📁 File Structure After Installation

```
Your Project/
├── .vscode/
│   └── settings.json     # VS Code settings
├── your-code-files.js    # Your actual code
└── ~/.mindcode_config.json  # MindCode config (auto-created)
```

## 💡 First Use Tips

1. **Start Simple**
   - Create a basic function
   - Add a TODO comment
   - Pause typing and watch for suggestions

2. **Use the Sidebar**
   - Keep the MindCode sidebar open
   - Click suggestions to insert code
   - Watch patterns being learned

3. **Be Patient**
   - MindCode learns from your patterns
   - The more you use it, the better it gets
   - Accept good suggestions to train it

4. **Experiment**
   - Try different file types (JS, TS, Python)
   - Use comments to trigger specific suggestions
   - Test manual prediction (`Ctrl+Shift+M`)

## 🎉 You're Ready!

If you can see suggestions in the sidebar and click to insert them, **MindCode is working perfectly!**

**Next Steps:**
- Check out the [README.md](README.md) for detailed usage
- Join our [GitHub Discussions](../../discussions) for tips
- Report issues on [GitHub Issues](../../issues)

---

**Happy coding with AI assistance!** 🧠✨ 