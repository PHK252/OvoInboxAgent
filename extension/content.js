(() => {
  if (window.ovoInboxLoaded) return;
  window.ovoInboxLoaded = true;

  const API_URL = "http://localhost:8000";
  const CREATOR_ID = 1;

  let lastAnalyzedFingerprint = "";
  let pendingFingerprint = "";
  let analysisTimer = null;
  let requestNumber = 0;
  let currentAnalysis = null;
  let currentEmail = null;
  let originalRecommendedReply = "";

  function getEmail() {
    const subjectElement = document.querySelector("h2.hP");
    if (!subjectElement) return null;

    const messageContainers = [
      ...document.querySelectorAll("div.adn")
    ];

    const messages = messageContainers
      .map(container => {
        const bodyElement = container.querySelector("div.a3s");
        if (!bodyElement) return null;

        const body = bodyElement.innerText.trim();
        if (!body) return null;

        const senderElement = container.querySelector("span[email]");
        const senderNameElement = container.querySelector("span.gD");

        return {
          sender_name:
            senderNameElement?.innerText.trim() ||
            senderElement?.innerText.trim() ||
            "Unknown",
          sender_email:
            senderElement?.getAttribute("email") || null,
          body
        };
      })
      .filter(Boolean);

    if (messages.length === 0) return null;

    const latestMessage = messages[messages.length - 1];

    const threadBody = messages
      .map((message, index) => [
        `MESSAGE ${index + 1}`,
        `FROM: ${message.sender_name}`,
        `EMAIL: ${message.sender_email || "Unknown"}`,
        "",
        message.body
      ].join("\n"))
      .join("\n\n------------------------------\n\n");

    return {
      subject: subjectElement.innerText.trim(),
      body: `FULL EMAIL CONVERSATION\n\n${threadBody}`,
      sender_name: latestMessage.sender_name,
      sender_email: latestMessage.sender_email
    };
  }

  function fingerprint(email) {
    return [
      email.sender_email,
      email.subject,
      email.body
    ].join("|");
  }

  function escapeHtml(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#039;"
    })[character]);
  }

  function setStatus(status, message) {
    const statusElement = document.getElementById("ovo-status");
    const launcher = document.getElementById("ovo-launcher");

    if (statusElement) {
      statusElement.className = `ovo-status ovo-status-${status}`;
      statusElement.innerHTML = `
        <span class="ovo-status-indicator"></span>
        ${escapeHtml(message)}
      `;
    }

    if (launcher) {
      launcher.classList.toggle("ovo-working", status === "loading");
      launcher.title = message;
    }
  }

  function showError(message) {
    document.getElementById("ovo-sidebar")?.classList.remove("ovo-loading");
    const results = document.getElementById("ovo-results");

    if (results) {
      results.innerHTML = `
        <div class="ovo-error">
          <strong>Something went wrong</strong>
          <p>${escapeHtml(message)}</p>
        </div>
      `;
    }

    setStatus("error", "Analysis failed");
  }

  function renderList(items) {
    if (!Array.isArray(items) || items.length === 0) {
      return "<p class='ovo-muted'>Not specified</p>";
    }

    return `<ul>${items.map(item =>
      `<li>${escapeHtml(item)}</li>`
    ).join("")}</ul>`;
  }

  function displayCategory(value) {
    return String(value || "Email analysis")
      .replace(/_/g, " ")
      .replace(/\b\w/g, character => character.toUpperCase());
  }

  function getThreadId() {
    const match = window.location.hash.match(/#(?:inbox|all|sent|drafts|starred|important|label\/[^/]+)\/([a-zA-Z0-9_-]+)/);
    return match?.[1] || null;
  }

  async function saveFeedback(action) {
    const status = document.getElementById("ovo-feedback-status");
    const finalReply =
      document.getElementById("ovo-reply-text")?.value || "";

    if (!currentEmail) {
      if (status) status.textContent = "No email selected.";
      return;
    }

    if (status) status.textContent = "Saving feedback...";

    const payload = {
      creator_id: CREATOR_ID,
      thread_id: getThreadId(),
      sender_email: currentEmail.sender_email,
      subject: currentEmail.subject,
      action,
      original_recommendation: originalRecommendedReply,
      final_reply: action === "rejected" ? null : finalReply
    };

    try {
      const response = await fetch(`${API_URL}/api/feedback`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not save feedback.");
      }

      if (status) {
        status.textContent = `Feedback saved...`;
      }

      console.log("OVO feedback saved:", data);

    } catch (error) {
      console.error("OVO feedback error:", error);

      if (status) {
        status.textContent =
          "Feedback could not be saved. Check the backend.";
      }
    }
  }

  function renderAnalysis(analysis) {
    document.getElementById("ovo-sidebar")?.classList.remove("ovo-loading");
    currentAnalysis = analysis;

    const results = document.getElementById("ovo-results");
    if (!results) return;

    const riskClass = String(
      analysis.risk_level || "medium"
    ).toLowerCase();

    const fitScore = Math.max(0, Math.min(100, Number(analysis.creator_fit_score ?? 0)));
    const reply = analysis.recommended_reply || "";
    const category = displayCategory(analysis.email_category);

    originalRecommendedReply = reply;

    results.innerHTML = `
      <div class="ovo-analysis-complete">
        <span class="ovo-complete-dot"></span>
        <span>Analysis complete</span>
      </div>

      <section class="ovo-opportunity-card">
        <div class="ovo-card-topline">
            <span class="ovo-result-label">
                EMAIL CLASSIFICATION: ${escapeHtml(analysis.email_category || "Not classified")}
            </span>
        </div>
        <p class="ovo-opportunity-summary">${escapeHtml(analysis.opportunity_summary || "No opportunity summary available.")}</p>
      </section>

      <section class="ovo-priority-grid" aria-label="Opportunity overview">
        <div class="ovo-priority-card">
          <span class="ovo-result-label">PROPOSED BUDGET</span>
          <strong>${escapeHtml(analysis.proposed_budget || "Not specified")}</strong>
        </div>
        <div class="ovo-priority-card">
          <span class="ovo-result-label">CREATOR FIT</span>
          <strong>${escapeHtml(fitScore)}<small>/100</small></strong>
          <div class="ovo-fit-track"><span style="width:${fitScore}%"></span></div>
        </div>
        <div class="ovo-priority-card">
          <span class="ovo-result-label">RISK LEVEL</span>
          <strong class="ovo-risk-pill ovo-risk-${escapeHtml(riskClass)}">${escapeHtml(analysis.risk_level || "Unknown")}</strong>
        </div>
      </section>

      <section class="ovo-action-card">
        <div class="ovo-action-icon" aria-hidden="true">→</div>
        <div>
          <div class="ovo-result-label">RECOMMENDED NEXT STEP</div>
          <p>${escapeHtml(analysis.recommended_action || "Review the opportunity and decide how to proceed.")}</p>
        </div>
      </section>

      <section class="ovo-details-section">
        <div class="ovo-section-heading">
          <span class="ovo-result-label">DEAL DETAILS</span>
        </div>
        <div class="ovo-detail-block">
          <div class="ovo-detail-label">Deliverables</div>
          ${renderList(analysis.deliverables)}
        </div>
        <div class="ovo-detail-stack">
          <div class="ovo-detail-block">
            <div class="ovo-detail-label">Platforms</div>
            ${renderList(analysis.platforms)}
          </div>
          <div class="ovo-detail-block">
            <div class="ovo-detail-label">Deadlines</div>
            ${renderList(analysis.deadlines)}
          </div>
        </div>
      </section>

      <details class="ovo-more-details">
        <summary>
          <span>Additional Details</span>
          <span class="ovo-expand-indicator" aria-hidden="true">+</span>
        </summary>
        <div class="ovo-expanded-content">
          <div class="ovo-detail-block">
            <div class="ovo-detail-label">Risk reasons</div>
            ${renderList(analysis.risk_reasons)}
          </div>
          <div class="ovo-detail-block">
            <div class="ovo-detail-label">Missing information</div>
            ${renderList(analysis.missing_information)}
          </div>
          <div class="ovo-terms-list">
            <div><span>Usage rights</span><strong>${escapeHtml(analysis.usage_rights || "Not specified")}</strong></div>
            <div><span>Exclusivity</span><strong>${escapeHtml(analysis.exclusivity_terms || "Not specified")}</strong></div>
            <div><span>Payment</span><strong>${escapeHtml(analysis.payment_terms || "Not specified")}</strong></div>
          </div>
        </div>
      </details>

      <section class="ovo-reply-section">
        <div class="ovo-reply-heading">
          <div>
            <h3>Suggested reply</h3>
          </div>
        </div>

        ${
          reply.trim()
            ? `
              <textarea id="ovo-reply-text" class="ovo-reply-text" aria-label="Suggested email reply">${escapeHtml(reply)}</textarea>

              <button id="ovo-insert-reply" class="ovo-primary-button">
                <span>Insert into Gmail reply</span>
                <span aria-hidden="true">↗</span>
              </button>

              <button id="ovo-copy-reply" class="ovo-secondary-button">
                Copy reply
              </button>

              <div class="ovo-feedback-actions">
                <button id="ovo-accept-draft" class="ovo-feedback-button ovo-accept-button">
                  <span aria-hidden="true">✓</span> Accept draft
                </button>
                <button id="ovo-reject-draft" class="ovo-feedback-button ovo-reject-button">
                  <span aria-hidden="true">×</span> Reject
                </button>
              </div>
              <div id="ovo-feedback-status" class="ovo-feedback-status" aria-live="polite"></div>
            `
            : `
              <div class="ovo-no-reply">
                <strong>No reply recommended</strong>
                <span>Review the recommended action above before responding.</span>
              </div>
            `
        }
      </section>
    `;

    document.getElementById("ovo-insert-reply")?.addEventListener(
      "click",
      insertReplyIntoGmail
    );

    document.getElementById("ovo-copy-reply")?.addEventListener(
      "click",
      copyReply
    );

    document.getElementById("ovo-accept-draft")?.addEventListener(
      "click",
      () => saveFeedback("accepted")
    );

    document.getElementById("ovo-reject-draft")?.addEventListener(
      "click",
      () => saveFeedback("rejected")
    );
  }

  async function copyReply() {
    const reply = document.getElementById("ovo-reply-text")?.value;
    if (!reply) return;

    try {
      await navigator.clipboard.writeText(reply);
      const button = document.getElementById("ovo-copy-reply");
      if (button) button.textContent = "Copied!";
    } catch (error) {
      showError("Could not copy the reply. Please select and copy it manually.");
    }
  }

  function findReplyButton() {
    const candidates = [
      ...document.querySelectorAll(
        'button[aria-label^="Reply"], [role="button"][aria-label^="Reply"]'
      )
    ];

    return candidates.find(element => {
      const rect = element.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0;
    });
  }

  function findGmailComposer() {
    const candidates = [
      ...document.querySelectorAll(
        '[contenteditable="true"][aria-label*="Message Body"]'
      ),
      ...document.querySelectorAll(
        '[contenteditable="true"][role="textbox"]'
      ),
      ...document.querySelectorAll(
        'div[contenteditable="true"].Am'
      )
    ];

    return candidates.find(element => {
      const rect = element.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0;
    });
  }

  function waitForComposer(timeout = 8000) {
    return new Promise(resolve => {
      const existing = findGmailComposer();

      if (existing) {
        resolve(existing);
        return;
      }

      const observer = new MutationObserver(() => {
        const composer = findGmailComposer();

        if (composer) {
          observer.disconnect();
          clearTimeout(timer);
          resolve(composer);
        }
      });

      observer.observe(document.body, {
        childList: true,
        subtree: true,
        attributes: true
      });

      const timer = setTimeout(() => {
        observer.disconnect();
        resolve(null);
      }, timeout);
    });
  }

  async function insertReplyIntoGmail() {
    const reply = document.getElementById("ovo-reply-text")?.value;

    if (!reply?.trim()) {
      showError("There is no suggested reply to insert.");
      return;
    }

    const button = document.getElementById("ovo-insert-reply");
    button.disabled = true;
    button.textContent = "Opening Gmail reply...";

    try {
      let composer = findGmailComposer();

      if (!composer) {
        const replyButton = findReplyButton();

        if (!replyButton) {
          throw new Error("Could not find Gmail's Reply button.");
        }

        replyButton.click();
        composer = await waitForComposer();
      }

      if (!composer) {
        throw new Error("Gmail's reply editor did not appear. Try clicking Reply manually.");
      }

      composer.focus();

      const inserted = document.execCommand(
        "insertText",
        false,
        reply
      );

      if (!inserted || !composer.innerText.includes(reply.slice(0, 20))) {
        composer.innerText = reply;
        composer.dispatchEvent(new InputEvent("input", {
          bubbles: true,
          inputType: "insertText",
          data: reply
        }));
      }

      composer.dispatchEvent(new Event("change", { bubbles: true }));
      button.textContent = "Inserted into Gmail";
      setStatus("complete", "Reply inserted — ready for review");

      const action = reply.trim() === originalRecommendedReply.trim()
        ? "accepted"
        : "edited";

      await saveFeedback(action);

    } catch (error) {
      console.error("OVO reply insertion error:", error);
      showError(error.message);
      button.disabled = false;
      button.textContent = "Try inserting again";
    }
  }

  async function analyzeEmail(email, emailFingerprint) {
    const thisRequest = ++requestNumber;
    currentEmail = email;

    setStatus("loading", "Analyzing email");
    document.getElementById("ovo-sidebar")?.classList.add("ovo-loading");

    const results = document.getElementById("ovo-results");

    if (results) {
      results.innerHTML = `
        <div class="ovo-progress">
          <div class="ovo-spinner"></div>
          <h3>Review in progress...</h3>
          <p>Your teammate is sorting through the email and preparing a response.</p>
          <div class="ovo-progress-track"><span></span></div>
          <span class="ovo-progress-caption">This can take a little while.</span>
        </div>
      `;
    }

    try {
      const response = await fetch(`${API_URL}/api/analyze-email`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          creator_id: CREATOR_ID,
          sender_name: email.sender_name,
          sender_email: email.sender_email,
          subject: email.subject,
          body: email.body
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || `API error: ${response.status}`);
      }

      if (thisRequest !== requestNumber) return;

      lastAnalyzedFingerprint = emailFingerprint;
      renderAnalysis(data.analysis);
      setStatus("complete", "Analysis complete");

    } catch (error) {
      if (thisRequest !== requestNumber) return;

      console.error("OVO analysis error:", error);
      showError(
        `${error.message}. Check that the FastAPI backend is running.`
      );
    }
  }

  function checkForEmail() {
    const email = getEmail();
    if (!email) return;

    const emailFingerprint = fingerprint(email);

    if (
      emailFingerprint === lastAnalyzedFingerprint ||
      emailFingerprint === pendingFingerprint
    ) {
      return;
    }

    pendingFingerprint = emailFingerprint;
    clearTimeout(analysisTimer);

    analysisTimer = setTimeout(() => {
      const latestEmail = getEmail();

      if (!latestEmail) return;

      const latestFingerprint = fingerprint(latestEmail);

      if (latestFingerprint !== pendingFingerprint) {
        pendingFingerprint = "";
        checkForEmail();
        return;
      }

      analyzeEmail(latestEmail, latestFingerprint);
    }, 1200);
  }

  function createSidebar() {
    if (document.getElementById("ovo-sidebar")) return;

    const launcher = document.createElement("button");
    launcher.id = "ovo-launcher";
    launcher.innerHTML = `
      <span class="ovo-launcher-label">OVO</span>
      <span class="ovo-launcher-spinner"></span>
    `;
    launcher.title = "Open OVO Inbox";

    const sidebar = document.createElement("aside");
    sidebar.id = "ovo-sidebar";

    sidebar.innerHTML = `
      <header class="ovo-header">
        <div class="ovo-brand">
          <div class="ovo-brand-name"><span>OVO</span> INBOX</div>
          <div class="ovo-brand-subtitle">An AI teammate that can help you make sense of incoming brand emails</div>
        </div>
        <button id="ovo-close" class="ovo-close" aria-label="Close sidebar">×</button>
      </header>

      <main class="ovo-content">
        <div id="ovo-results">
          <div class="ovo-empty">
            Open an email in Gmail to begin.
          </div>
        </div>
      </main>
    `;

    document.body.appendChild(launcher);
    document.body.appendChild(sidebar);

    launcher.addEventListener("click", () => {
      sidebar.classList.add("ovo-open");
      launcher.hidden = true;
    });

    document.getElementById("ovo-close").addEventListener("click", () => {
      sidebar.classList.remove("ovo-open");
      launcher.hidden = false;
    });
  }

  function updateEmailSubject() {
    const subject = document.querySelector("h2.hP")?.innerText.trim();
    const subjectElement = document.getElementById("ovo-email-subject");

    if (subject && subjectElement) {
      subjectElement.textContent = subject;
    }
  }

  function initialize() {
    createSidebar();

    setInterval(() => {
      updateEmailSubject();
      checkForEmail();
    }, 1000);

    checkForEmail();
  }

  initialize();
})();