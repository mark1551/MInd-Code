#!/usr/bin/env node

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

console.log('🧠 MindCode Cursor Extension Installer');
console.log('=====================================\n');

// Check if we're in the right directory
if (!fs.existsSync('package.json')) {
    console.error('❌ Error: package.json not found. Please run this script from the project root.');
    process.exit(1);
}

try {
    console.log('📦 Installing dependencies...');
    execSync('npm install', { stdio: 'inherit' });
    
    console.log('\n🔨 Compiling TypeScript...');
    execSync('npm run compile', { stdio: 'inherit' });
    
    console.log('\n✅ MindCode extension built successfully!');
    console.log('\n🚀 To install in Cursor:');
    console.log('1. Open Cursor');
    console.log('2. Go to Extensions (Ctrl+Shift+X)');
    console.log('3. Click the "..." menu and select "Install from VSIX"');
    console.log('4. Navigate to this folder and select the .vsix file (if available)');
    console.log('\n📖 For development:');
    console.log('1. Open this folder in Cursor');
    console.log('2. Press F5 to run the extension in debug mode');
    console.log('\n🧠 MindCode is ready to predict your code!');
    
} catch (error) {
    console.error('❌ Installation failed:', error.message);
    console.log('\n🔧 Manual installation steps:');
    console.log('1. Run: npm install');
    console.log('2. Run: npm run compile');
    console.log('3. Open project in Cursor and press F5 to debug');
    process.exit(1);
} 