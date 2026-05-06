// ThinkCheck Lite 后台服务脚本
// 处理右键菜单、API调用、消息路由

const API_URL = "https://YOUR_API_URL.com/api/v1/check";  // 替换为实际部署地址

// 安装时初始化右键菜单
chrome.runtime.onInstalled.addListener(() => {
    console.log("ThinkCheck Lite 插件已安装");
    chrome.contextMenus.create({
        id: "thinkcheck",
        title: "用 ThinkCheck 检查矛盾",
        contexts: ["selection"]
    });
});

// 监听右键菜单点击
chrome.contextMenus.onClicked.addListener((info, tab) => {
    if (info.menuItemId === "thinkcheck" && info.selectionText) {
        const text = info.selectionText.trim();
        if (text.length < 10) {
            chrome.notifications.create({
                type: "basic",
                iconUrl: "icons/icon128.png",
                title: "ThinkCheck Lite",
                message: "文本太短，请选择至少10个字符的内容进行检查"
            });
            return;
        }
        chrome.tabs.sendMessage(tab.id, { action: "checkText", text: text });
    }
});

// 监听来自content script的API请求
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === "checkApi") {
        fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: request.text })
        })
        .then(r => r.json())
        .then(data => sendResponse({ success: true, data }))
        .catch(err => sendResponse({ success: false, error: err.message }));
        return true; // 保持消息通道开放
    }
});