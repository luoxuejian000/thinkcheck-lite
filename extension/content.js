// ThinkCheck Lite 内容脚本 - 在网页中注入检测结果面板

let isChecking = false;
let currentPanel = null;

// 监听来自background的消息
chrome.runtime.onMessage.addListener((request) => {
    if (request.action === "checkText") {
        checkText(request.text);
    }
});

// 核心检测函数
async function checkText(text) {
    if (isChecking) return;
    isChecking = true;
    showLoading();

    try {
        const response = await chrome.runtime.sendMessage({ action: "checkApi", text: text });
        if (response.success) {
            showResults(response.data, text);
        } else {
            showError("检测失败", response.error);
        }
    } catch (err) {
        showError("网络错误", "无法连接到检测服务，请检查网络或稍后重试");
    } finally {
        isChecking = false;
        hideLoading();
    }
}

// 显示加载指示器
function showLoading() {
    const existingLoader = document.getElementById("tc-loader");
    if (existingLoader) existingLoader.remove();

    const loader = document.createElement("div");
    loader.id = "tc-loader";
    loader.innerHTML = `
        <div style="text-align:center;padding:24px 32px;background:linear-gradient(135deg,#1e3a5f,#2c3e50);border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,0.3);position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);z-index:99999;font-family:sans-serif;color:white;min-width:240px">
            <div style="width:48px;height:48px;border:3px solid rgba(255,255,255,0.2);border-top:3px solid #6ab0f3;border-radius:50%;animation:tc-spin 1.2s linear infinite;margin:0 auto 16px"></div>
            <div style="font-size:15px;font-weight:500;margin-bottom:4px">正在分析文本</div>
            <div style="font-size:12px;color:rgba(255,255,255,0.6)">寻找逻辑矛盾...</div>
        </div>
        <style>@keyframes tc-spin{0%{transform:rotate(0deg)}100%{transform:rotate(360deg)}}</style>
    `;
    document.body.appendChild(loader);
}

function hideLoading() {
    const loader = document.getElementById("tc-loader");
    if (loader) {
        loader.style.animation = "tc-fadeOut 0.2s ease forwards";
        setTimeout(() => loader.remove(), 200);
        const style = document.createElement('style');
        style.textContent = "@keyframes tc-fadeOut { from { opacity: 1; } to { opacity: 0; transform: translate(-50%, -50%) scale(0.9); } }";
        document.head.appendChild(style);
        setTimeout(() => style.remove(), 200);
    }
}

// 显示结果面板
function showResults(data, originalText) {
    if (currentPanel) {
        currentPanel.style.animation = "tc-panelFadeOut 0.2s ease forwards";
        setTimeout(() => currentPanel.remove(), 200);
        const style = document.createElement('style');
        style.textContent = "@keyframes tc-panelFadeOut { from { opacity: 1; transform: translateY(0); } to { opacity: 0; transform: translateY(20px); } }";
        document.head.appendChild(style);
        setTimeout(() => style.remove(), 200);
    }

    const panel = document.createElement("div");
    panel.id = "tc-panel";
    panel.style.cssText = `
        position:fixed;
        bottom:24px;
        right:24px;
        width:420px;
        max-height:85vh;
        background:linear-gradient(135deg,#1e3a5f,#2c3e50);
        border-radius:16px;
        box-shadow:0 15px 50px rgba(0,0,0,0.4);
        z-index:99998;
        font-family:'Inter',system-ui,-apple-system,sans-serif;
        overflow:hidden;
        display:flex;
        flex-direction:column;
        border:1px solid rgba(255,255,255,0.1);
    `;

    let contradictionsHTML = "";
    if (data.count > 0) {
        data.contradictions.forEach((c, i) => {
            let typeColor = c.type === "antonym" ? "#e74c3c" : c.type === "numeric" ? "#3498db" : "#9b59b6";
            let typeLabel = c.type === "antonym" ? "反义词矛盾" : c.type === "numeric" ? "数字矛盾" : "时序矛盾";
            contradictionsHTML += `
            <div class="tc-result-card" style="animation-delay: ${i * 0.1}s;padding:14px 16px;border-bottom:1px solid rgba(255,255,255,0.08);">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
                    <span style="background:${typeColor}20;color:${typeColor};font-size:12px;font-weight:600;padding:3px 10px;border-radius:20px">${typeLabel}</span>
                    <span style="font-size:12px;color:rgba(255,255,255,0.6);display:flex;align-items:center;gap:6px">
                        <div style="width:40px;height:3px;background:rgba(255,255,255,0.2);border-radius:2px;overflow:hidden">
                            <div style="height:100%;background:${typeColor};width:${c.confidence*100}%;border-radius:2px"></div>
                        </div>
                        ${Math.round(c.confidence*100)}%
                    </span>
                </div>
                <div style="font-size:14px;color:#e8eef4;margin-bottom:8px;font-weight:500">${c.description}</div>
                <div style="font-size:13px;color:rgba(255,255,255,0.8);background:rgba(255,255,255,0.05);padding:8px 12px;border-radius:8px;border-left:3px solid ${typeColor};margin-bottom:4px">
                    <strong style="color:#6ab0f3">A:</strong> ${c.sentence_a}
                </div>
                <div style="font-size:13px;color:rgba(255,255,255,0.8);background:rgba(255,255,255,0.05);padding:8px 12px;border-radius:8px;border-left:3px solid ${typeColor}">
                    <strong style="color:#6ab0f3">B:</strong> ${c.sentence_b}
                </div>
            </div>`;
        });
    } else {
        contradictionsHTML = `
            <div style="text-align:center;padding:48px 24px;color:#27ae60">
                <div style="font-size:48px;margin-bottom:16px">✅</div>
                <div style="font-size:16px;font-weight:500">未发现明显矛盾</div>
                <div style="font-size:13px;color:rgba(255,255,255,0.6);margin-top:8px">文本逻辑一致</div>
            </div>
        `;
    }

    panel.innerHTML = `
        <div style="background:linear-gradient(135deg,#4a90c2,#2d5a87);color:white;padding:16px;display:flex;justify-content:space-between;align-items:center">
            <div style="display:flex;align-items:center;gap:10px">
                <span style="font-size:20px">${data.count > 0 ? '⚠️' : '🧠'}</span>
                <h3 style="margin:0;font-size:16px;font-weight:600">ThinkCheck Lite</h3>
            </div>
            <button id="tc-close" style="background:none;border:none;color:white;font-size:22px;cursor:pointer;padding:4px 8px;border-radius:6px;transition:background 0.2s" title="关闭">×</button>
        </div>
        <div style="padding:12px 16px;background:rgba(255,255,255,0.05);border-bottom:1px solid rgba(255,255,255,0.08);font-size:13px;color:rgba(255,255,255,0.7);display:flex;justify-content:space-between">
            <span>发现 <strong style="color:#6ab0f3">${data.count}</strong> 个矛盾</span>
            <span>耗时 ${data.processing_time_ms}ms</span>
        </div>
        <div style="overflow-y:auto;flex:1;max-height:500px">${contradictionsHTML}</div>
        <div style="padding:10px 16px;border-top:1px solid rgba(255,255,255,0.08);background:rgba(255,255,255,0.03);text-align:center;font-size:11px;color:rgba(255,255,255,0.5)">
            <a href="https://github.com/luoxuejian000/-thinkcheck-lib-" target="_blank" style="color:#6ab0f3;text-decoration:none">ThinkCheck Harmony</a> | 晶脉哲学谐振理论
        </div>
    `;

    document.body.appendChild(panel);
    currentPanel = panel;

    const closeBtn = panel.querySelector("#tc-close");
    closeBtn.onclick = () => {
        panel.style.animation = "tc-panelFadeOut 0.2s ease forwards";
        setTimeout(() => panel.remove(), 200);
        currentPanel = null;
        const style = document.createElement('style');
        style.textContent = "@keyframes tc-panelFadeOut { from { opacity: 1; } to { opacity: 0; transform: translateY(20px); } }";
        document.head.appendChild(style);
        setTimeout(() => style.remove(), 200);
    };

    closeBtn.onmouseenter = () => closeBtn.style.background = "rgba(255,255,255,0.1)";
    closeBtn.onmouseleave = () => closeBtn.style.background = "none";
}

// 显示错误提示
function showError(title, message) {
    const existingToast = document.getElementById("tc-error-toast");
    if (existingToast) existingToast.remove();

    const toast = document.createElement("div");
    toast.id = "tc-error-toast";
    toast.style.cssText = `
        position:fixed;
        top:24px;
        left:50%;
        transform:translateX(-50%);
        background:linear-gradient(135deg,#c0392b,#a93226);
        color:white;
        padding:14px 24px;
        border-radius:12px;
        box-shadow:0 8px 30px rgba(192,57,43,0.4);
        z-index:99999;
        font-family:'Inter',system-ui,-apple-system,sans-serif;
        display:flex;
        align-items:center;
        gap:12px;
        max-width:400px;
        border:1px solid rgba(255,255,255,0.2);
    `;

    toast.innerHTML = `
        <span style="font-size:20px">❌</span>
        <div>
            <div style="font-weight:600;font-size:14px;margin-bottom:2px">${title}</div>
            <div style="font-size:13px;opacity:0.9">${message}</div>
        </div>
    `;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.animation = "tc-toastFadeOut 0.3s ease forwards";
        setTimeout(() => toast.remove(), 300);
        const style = document.createElement('style');
        style.textContent = "@keyframes tc-toastFadeOut { from { opacity: 1; transform: translateX(-50%) translateY(0); } to { opacity: 0; transform: translateX(-50%) translateY(-10px); } }";
        document.head.appendChild(style);
        setTimeout(() => style.remove(), 300);
    }, 4000);
}

// 显示消息（保持兼容性）
function showMessage(msg, type) {
    showError(type === "error" ? "错误" : "提示", msg);
}