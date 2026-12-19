const API_URL = "http://localhost:8000";

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== "OVO_API_REQUEST") {
    return;
  }

  async function makeRequest() {
    try {
      const response = await fetch(`${API_URL}${message.path}`, {
        method: message.method || "GET",
        headers: {
          "Content-Type": "application/json"
        },
        ...(message.body
          ? { body: JSON.stringify(message.body) }
          : {})
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || `API returned ${response.status}`
        );
      }

      sendResponse({
        ok: true,
        data
      });

    } catch (error) {
      console.error("OVO background API error:", error);

      sendResponse({
        ok: false,
        error: error.message
      });
    }
  }

  makeRequest();

  return true;
});