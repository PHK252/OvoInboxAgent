import { useEffect, useMemo, useState } from "react";
import {
  Archive,
  ArrowUpRight,
  Bell,
  Check,
  ChevronDown,
  FileText,
  Inbox,
  MessageSquareText,
  MoreHorizontal,
  Paperclip,
  Plus,
  RefreshCw,
  Search,
  Send,
  Settings,
  ShieldAlert,
  Sparkles,
  Star,
  Users,
} from "lucide-react";
import "./App.css";

const API_URL = "http://localhost:8000";

type Email = {
  id: number;
  sender: string;
  initials: string;
  brand: string;
  subject: string;
  preview: string;
  time: string;
  category: string;
  amount: string;
  risk: "Low" | "Medium" | "High";
  unread: boolean;
  body: string;
  deliverables: string[];
  platforms: string[];
  deadlines: string[];
  usageRights: string | null;
  exclusivityTerms: string | null;
  paymentTerms: string | null;
  missingInformation: string[];
  creatorFitScore: number | null;
  riskReasons: string[];
  summary: string;
  recommendation: string;
  reply: string;
  hasAnalysis: boolean;
};

type APIEmail = {
  id: number;
  sender_name: string;
  sender_email: string | null;
  brand_name: string | null;
  subject: string;
  body: string;
  is_read: boolean;
  is_archived: boolean;
  received_at: string | null;
  analysis: {
    email_category: string | null;
    opportunity_summary: string | null;
    proposed_budget: string | null;
    deliverables: string[];
    platforms: string[];
    deadlines: string[];
    usage_rights: string | null;
    exclusivity_terms: string | null;
    payment_terms: string | null;
    missing_information: string[];
    creator_fit_score: number | null;
    risk_level: string | null;
    risk_reasons: string[];
    recommended_action: string | null;
    recommended_reply: string | null;
  } | null;
};

type Feedback = {
  id: number;
  creator_id: number;
  thread_id: string | null;
  sender_email: string | null;
  subject: string;
  action: "accepted" | "edited" | "rejected" | string;
  original_recommendation: string | null;
  final_reply: string | null;
  created_at: string | null;
};

function formatEmail(email: APIEmail): Email {
  const analysis = email.analysis;
  const sender = email.sender_name;
  const rawRisk = analysis?.risk_level?.toLowerCase();

  const risk: Email["risk"] =
    rawRisk === "high"
      ? "High"
      : rawRisk === "low"
        ? "Low"
        : "Medium";

  const categoryLabels: Record<string, string> = {
    brand_inquiry: "Brand inquiry",
    negotiation: "Negotiation",
    follow_up: "Follow-up",
    existing_deal: "Existing deal",
    potential_scam: "Potential scam",
    spam: "Spam",
    other: "Other",
  };

  const rawCategory = analysis?.email_category ?? "other";

  return {
    id: email.id,
    sender,
    initials: sender
      .split(" ")
      .map((part) => part[0])
      .join("")
      .slice(0, 2)
      .toUpperCase(),
    brand: email.brand_name ?? sender,
    subject: email.subject,
    preview: email.body.replace(/\s+/g, " ").slice(0, 90) + "...",
    time: email.received_at
      ? new Date(email.received_at).toLocaleTimeString([], {
          hour: "numeric",
          minute: "2-digit",
        })
      : "",
    category: categoryLabels[rawCategory] ?? "Other",
    amount: analysis?.proposed_budget ?? "Unspecified",
    risk,
    unread: !email.is_read,
    body: email.body,
    deliverables: analysis?.deliverables ?? [],
    platforms: analysis?.platforms ?? [],
    deadlines: analysis?.deadlines ?? [],
    usageRights: analysis?.usage_rights ?? null,
    exclusivityTerms: analysis?.exclusivity_terms ?? null,
    paymentTerms: analysis?.payment_terms ?? null,
    missingInformation: analysis?.missing_information ?? [],
    creatorFitScore: analysis?.creator_fit_score ?? null,
    riskReasons: analysis?.risk_reasons ?? [],
    summary: analysis?.opportunity_summary ?? "No analysis available.",
    recommendation:
      analysis?.recommended_action ?? "No recommendation available.",
    reply: analysis?.recommended_reply ?? "",
    hasAnalysis: Boolean(analysis?.opportunity_summary),
  };
}

const categories = [
  "All mail",
  "Brand inquiry",
  "Negotiation",
  "Follow-up",
  "Existing deal",
  "Potential scam",
  "Spam",
];

function App() {
  const [activeView, setActiveView] = useState<"inbox" | "feedback">("inbox");
  const [feedback, setFeedback] = useState<Feedback[]>([]);
  const [feedbackLoading, setFeedbackLoading] = useState(false);
  const [feedbackRefresh, setFeedbackRefresh] = useState(0);
  const [feedbackError, setFeedbackError] = useState("");
  const [emails, setEmails] = useState<Email[]>([]);
  const [selectedId, setSelectedId] = useState<number | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [activeCategory, setActiveCategory] = useState("All mail");
  const [search, setSearch] = useState("");
  const [showReply, setShowReply] = useState(false);
  const [replyText, setReplyText] = useState("");

  const [analyzingId, setAnalyzingId] = useState<number | null>(null);
  const [analysisError, setAnalysisError] = useState("");
  const [analyzedIds, setAnalyzedIds] = useState<number[]>([]);

  useEffect(() => {
    async function loadEmails() {
      try {
        const response = await fetch(`${API_URL}/api/emails`);

        if (!response.ok) {
          throw new Error("Could not load emails from the backend.");
        }

        const data: APIEmail[] = await response.json();
        const formattedEmails = data.map(formatEmail);

        setEmails(formattedEmails);
        setSelectedId(formattedEmails[0]?.id ?? null);
        setReplyText(formattedEmails[0]?.reply ?? "");
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "Something went wrong."
        );
      } finally {
        setLoading(false);
      }
    }

    loadEmails();
  }, []);

  useEffect(() => {
    if (activeView !== "feedback") return;

    let cancelled = false;

    async function loadFeedback() {
      setFeedbackLoading(true);
      setFeedbackError("");

      try {
        const response = await fetch(
          `${API_URL}/api/feedback?creator_id=1&limit=100`
        );

        if (!response.ok) {
          throw new Error("Could not load manager feedback.");
        }

        const data: Feedback[] = await response.json();
        if (!cancelled) setFeedback(data);
      } catch (err) {
        if (!cancelled) {
          setFeedbackError(
            err instanceof Error ? err.message : "Something went wrong."
          );
        }
      } finally {
        if (!cancelled) setFeedbackLoading(false);
      }
    }

    loadFeedback();

    return () => {
      cancelled = true;
    };
  }, [activeView, feedbackRefresh]);

  const selectedEmail = emails.find((email) => email.id === selectedId);

  const filteredEmails = useMemo(() => {
    return emails.filter((email) => {
      const matchesCategory =
        activeCategory === "All mail" || email.category === activeCategory;

      const query = search.toLowerCase();

      const matchesSearch =
        !query ||
        [email.brand, email.sender, email.subject, email.preview]
          .join(" ")
          .toLowerCase()
          .includes(query);

      return matchesCategory && matchesSearch;
    });
  }, [emails, activeCategory, search]);

  function selectEmail(email: Email) {
    setSelectedId(email.id);
    setShowReply(false);
    setReplyText(email.reply);
    setAnalysisError("");

    setEmails((current) =>
      current.map((item) =>
        item.id === email.id ? { ...item, unread: false } : item
      )
    );
  }

  function markReviewed() {
    if (!selectedEmail) return;

    setEmails((current) =>
      current.map((item) =>
        item.id === selectedEmail.id ? { ...item, unread: false } : item
      )
    );
  }

  async function analyzeEmail() {
    if (!selectedEmail || analyzingId !== null) return;

    const emailId = selectedEmail.id;

    setAnalyzingId(emailId);
    setAnalysisError("");
    setShowReply(false);

    try {
      const response = await fetch(
        `${API_URL}/api/emails/${emailId}/analyze`,
        {
          method: "POST",
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => null);

        throw new Error(
          errorData?.detail ??
            `Analysis failed with status ${response.status}.`
        );
      }

      const refreshResponse = await fetch(
        `${API_URL}/api/emails/${emailId}`
      );

      if (!refreshResponse.ok) {
        throw new Error(
          "Analysis succeeded, but the updated email could not be loaded."
        );
      }

      const updatedEmail: APIEmail = await refreshResponse.json();
      const formattedEmail = formatEmail(updatedEmail);

      setEmails((current) =>
        current.map((email) =>
          email.id === emailId ? formattedEmail : email
        )
      );

      setReplyText(formattedEmail.reply);

      setAnalyzedIds((current) =>
        current.includes(emailId) ? current : [...current, emailId]
      );
    } catch (err) {
      setAnalysisError(
        err instanceof Error
          ? err.message
          : "Something went wrong during analysis."
      );
    } finally {
      setAnalyzingId(null);
    }
  }

  const unreadCount = emails.filter((email) => email.unread).length;

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">O</div>
          <span>
            ovo<span className="brand-light">.</span>
          </span>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <button className="workspace-switch">
          <div className="workspace-avatar">A</div>
          <span>Alex Morgan</span>
          <ChevronDown size={15} />
        </button>

        <div className="nav-section-label">YOUR WORKSPACE</div>

        <nav className="main-nav">
          <button
            className={`nav-item ${activeView === "inbox" ? "active" : ""}`}
            onClick={() => setActiveView("inbox")}
          >
            <Inbox size={18} />
            <span>Inbox</span>
            {unreadCount > 0 && (
              <span className="nav-count">{unreadCount}</span>
            )}
          </button>

          <button
            className={`nav-item ${activeView === "feedback" ? "active" : ""}`}
            onClick={() => setActiveView("feedback")}
          >
            <MessageSquareText size={18} />
            <span>Feedback</span>
            {feedback.length > 0 && (
              <span className="nav-count">{feedback.length}</span>
            )}
          </button>

          <button className="nav-item">
            <Send size={18} />
            <span>Sent</span>
          </button>

          <button className="nav-item">
            <FileText size={18} />
            <span>Deals</span>
          </button>

          <button className="nav-item">
            <Users size={18} />
            <span>Creators</span>
          </button>
        </nav>

        <div className="sidebar-bottom">
          <button className="nav-item">
            <Settings size={18} />
            <span>Settings</span>
          </button>

          <div className="profile-row">
            <div className="profile-avatar">AM</div>
            <div className="profile-info">
              <strong>Alex Morgan</strong>
              <span>Talent Manager</span>
            </div>
            <MoreHorizontal size={18} />
          </div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div>
            <div className="eyebrow">
              YOUR WORKSPACE / {activeView === "feedback" ? "LEARNING" : "EMAIL"}
            </div>
            <h1>{activeView === "feedback" ? "Manager feedback" : "Inbox"}</h1>
            <p className="page-subtitle">
              {activeView === "feedback"
                ? "Review how managers respond to your AI teammate's recommendations."
                : "Your brand conversations, organized by your AI teammate."}
            </p>
          </div>

          <div className="topbar-actions">
            <button className="icon-button" aria-label="Notifications">
              <Bell size={18} />
            </button>

            {activeView === "inbox" ? (
              <button className="connect-button">
                <Plus size={16} />
                Connect inbox
              </button>
            ) : (
              <button
                className="connect-button"
                onClick={() => setFeedbackRefresh((value) => value + 1)}
              >
                <RefreshCw size={15} />
                Refresh feedback
              </button>
            )}
          </div>
        </header>

        {activeView === "feedback" ? (
          <section className="feedback-dashboard">
            {feedbackLoading && (
              <div className="feedback-message">Loading manager feedback...</div>
            )}

            {feedbackError && (
              <div className="feedback-error">{feedbackError}</div>
            )}

            {!feedbackLoading && !feedbackError && (
              <>
                <div className="feedback-dashboard-heading">
                  <div>
                    <h2>Feedback overview</h2>
                    <p>Manager decisions recorded from the OVO Inbox extension.</p>
                  </div>
                  <span className="feedback-updated">
                    Latest {feedback.length} records
                  </span>
                </div>

                <div className="feedback-stat-grid">
                  <article className="feedback-stat-card">
                    <span className="feedback-stat-label">TOTAL DECISIONS</span>
                    <strong>{feedback.length}</strong>
                    <span className="feedback-stat-note">Recorded manager actions</span>
                  </article>

                  <article className="feedback-stat-card">
                    <span className="feedback-stat-label">ACCEPTANCE RATE</span>
                    <strong>
                      {feedback.length
                        ? Math.round(
                            (feedback.filter((item) => item.action === "accepted").length /
                              feedback.length) *
                              100
                          )
                        : 0}%
                    </strong>
                    <span className="feedback-stat-note">Accepted without edits</span>
                  </article>

                  <article className="feedback-stat-card">
                    <span className="feedback-stat-label">EDITED</span>
                    <strong>
                      {feedback.filter((item) => item.action === "edited").length}
                    </strong>
                    <span className="feedback-stat-note">Replies changed by managers</span>
                  </article>

                  <article className="feedback-stat-card">
                    <span className="feedback-stat-label">REJECTED</span>
                    <strong>
                      {feedback.filter((item) => item.action === "rejected").length}
                    </strong>
                    <span className="feedback-stat-note">Recommendations declined</span>
                  </article>
                </div>

                <div className="feedback-section-heading">
                  <div>
                    <h2>Recent decisions</h2>
                    <p>
                      Compare the original AI recommendation with the manager's final reply.
                    </p>
                  </div>
                </div>

                {feedback.length === 0 ? (
                  <div className="feedback-empty">
                    <MessageSquareText size={28} />
                    <strong>No feedback recorded yet</strong>
                    <span>
                      Accept, edit, or reject a suggested reply in Gmail to see it here.
                    </span>
                  </div>
                ) : (
                  <div className="feedback-list">
                    {feedback.map((item) => (
                      <article className="feedback-record" key={item.id}>
                        <div className="feedback-record-top">
                          <div className="feedback-record-title">
                            <h3>{item.subject}</h3>
                            <span>{item.sender_email || "Sender not recorded"}</span>
                          </div>
                          <span className={`feedback-action ${item.action}`}>
                            {item.action}
                          </span>
                        </div>

                        <div className="feedback-record-meta">
                          <span>Feedback #{item.id}</span>
                          <span>
                            {item.created_at
                              ? new Date(item.created_at).toLocaleString()
                              : "Date unavailable"}
                          </span>
                        </div>

                        <div className="feedback-comparison">
                          <div>
                            <span className="feedback-copy-label">
                              ORIGINAL AI RECOMMENDATION
                            </span>
                            <p>
                              {item.original_recommendation || "Not recorded."}
                            </p>
                          </div>
                          <div>
                            <span className="feedback-copy-label">
                              MANAGER'S FINAL REPLY
                            </span>
                            <p>
                              {item.final_reply ||
                                (item.action === "rejected"
                                  ? "Recommendation rejected."
                                  : "Not recorded.")}
                            </p>
                          </div>
                        </div>
                      </article>
                    ))}
                  </div>
                )}
              </>
            )}
          </section>
        ) : (
        <div className="content-grid">
          {loading && <p>Loading inbox...</p>}

          {error && <p className="error-message">{error}</p>}

          <section className="email-list-panel">
            <div className="list-toolbar">
              <div className="list-heading">
                <h2>Messages</h2>
                <span className="message-count">{emails.length}</span>
              </div>

              <button className="icon-button small" aria-label="More options">
                <MoreHorizontal size={18} />
              </button>
            </div>

            <div className="search-box">
              <Search size={16} />
              <input
                value={search}
                onChange={(event) => setSearch(event.target.value)}
                placeholder="Search emails..."
              />
              <span className="search-shortcut">⌘ K</span>
            </div>

            <div className="category-list">
              {categories.map((category) => (
                <button
                  key={category}
                  className={`category-button ${
                    activeCategory === category ? "selected" : ""
                  }`}
                  onClick={() => setActiveCategory(category)}
                >
                  {category}

                  {category === "All mail" && (
                    <span>{emails.length}</span>
                  )}
                </button>
              ))}
            </div>

            <div className="email-list">
              {!loading &&
                filteredEmails.map((email) => (
                  <button
                    key={email.id}
                    className={`email-card ${
                      selectedId === email.id ? "selected" : ""
                    }`}
                    onClick={() => selectEmail(email)}
                  >
                    <div className="email-card-top">
                      <div className="sender-line">
                        <span
                          className={`sender-dot ${
                            email.unread ? "unread" : ""
                          }`}
                        />
                        <strong>{email.brand}</strong>
                      </div>

                      <span className="email-time">{email.time}</span>
                    </div>

                    <div className="email-subject">{email.subject}</div>
                    <div className="email-preview">{email.preview}</div>

                    <div className="email-card-bottom">
                      <span
                        className={`category-tag ${
                          email.category === "Potential scam" ? "danger" : ""
                        }`}
                      >
                        {email.category}
                      </span>

                      <span
                        className={`risk-indicator ${email.risk.toLowerCase()}`}
                      >
                        {email.risk === "High" && <ShieldAlert size={12} />}
                        {email.risk} risk
                      </span>
                    </div>
                  </button>
                ))}

              {!loading && filteredEmails.length === 0 && (
                <div className="empty-state">No matching emails found.</div>
              )}
            </div>
          </section>

          {selectedEmail ? (
            <section className="detail-panel">
              <div className="detail-toolbar">
                <div className="detail-toolbar-left">
                  <span className="detail-folder">
                    <Inbox size={14} /> Inbox
                  </span>

                  <span className="toolbar-divider">/</span>

                  <span className="detail-folder">
                    {selectedEmail.category}
                  </span>
                </div>

                <div className="detail-toolbar-actions">
                  <button
                    className="icon-button small"
                    title="Mark reviewed"
                    onClick={markReviewed}
                  >
                    <Check size={17} />
                  </button>

                  <button className="icon-button small" title="Archive">
                    <Archive size={17} />
                  </button>

                  <button className="icon-button small" title="More">
                    <MoreHorizontal size={18} />
                  </button>
                </div>
              </div>

              <div className="email-detail-content">
                <div className="subject-row">
                  <h2>{selectedEmail.subject}</h2>
                  <button className="icon-button small">
                    <Star size={17} />
                  </button>
                </div>

                <div className="sender-detail">
                  <div className="sender-avatar">
                    {selectedEmail.initials}
                  </div>

                  <div className="sender-meta">
                    <strong>{selectedEmail.sender}</strong>
                    <span>{selectedEmail.brand} · to Alex Morgan</span>
                  </div>

                  <span className="detail-time">{selectedEmail.time}</span>
                </div>

                <div className="email-body">
                  {selectedEmail.body.split("\n").map((line, index) => (
                    <p key={index}>{line || "\u00A0"}</p>
                  ))}
                </div>

                {selectedEmail.deliverables.length > 0 && (
                  <div className="attachment-row">
                    <Paperclip size={15} />
                    <span>
                      {selectedEmail.deliverables.length} proposed deliverables
                    </span>
                    <ArrowUpRight size={14} />
                  </div>
                )}

                <div className="ai-analysis">
                  <div className="ai-card-header">
                    <div className="ai-icon">
                      <Sparkles size={16} />
                    </div>

                    <div>
                      <strong>AI teammate analysis</strong>
                      <span>
                        {analyzedIds.includes(selectedEmail.id)
                          ? "Analyzed with Adaption"
                          : selectedEmail.hasAnalysis
                            ? "Saved analysis"
                            : "Not yet analyzed"}
                      </span>
                    </div>

                    <button
                      className="secondary-button"
                      onClick={analyzeEmail}
                      disabled={analyzingId !== null}
                    >
                      <Sparkles size={14} />
                      {analyzingId === selectedEmail.id
                        ? "Analyzing..."
                        : "Analyze with AI"}
                    </button>
                  </div>

                  {analysisError && (
                    <p className="error-message">{analysisError}</p>
                  )}

                  <div className="analysis-summary">
                    <span className="analysis-label">
                      OPPORTUNITY SUMMARY
                    </span>
                    <p>{selectedEmail.summary}</p>
                  </div>

                  <div className="deal-facts">
                    <div>
                      <span className="analysis-label">PROPOSED BUDGET</span>
                      <strong className="budget-value">
                        {selectedEmail.amount}
                      </strong>
                    </div>

                    <div>
                      <span className="analysis-label">RISK LEVEL</span>
                      <strong
                        className={`risk-value ${selectedEmail.risk.toLowerCase()}`}
                      >
                        {selectedEmail.risk}
                      </strong>
                    </div>
                  </div>

                  {selectedEmail.creatorFitScore !== null && (
                    <div className="fit-score-section">
                      <div className="fit-score-heading">
                        <span className="analysis-label">CREATOR FIT</span>
                        <strong>{selectedEmail.creatorFitScore}/100</strong>
                      </div>

                      <div className="fit-score-track">
                        <div
                          className="fit-score-fill"
                          style={{
                            width: `${Math.max(
                              0,
                              Math.min(100, selectedEmail.creatorFitScore)
                            )}%`,
                          }}
                        />
                      </div>
                    </div>
                  )}

                  <div className="deliverables-section">
                    <span className="analysis-label">DELIVERABLES</span>

                    {selectedEmail.deliverables.length ? (
                      <div className="deliverable-list">
                        {selectedEmail.deliverables.map((item) => (
                          <span key={item}>
                            <Check size={13} /> {item}
                          </span>
                        ))}
                      </div>
                    ) : (
                      <p className="muted-text">
                        No deliverables specified.
                      </p>
                    )}
                  </div>

                  <div className="contract-section">
                    <span className="analysis-label">CONTRACT TERMS</span>

                    <div className="contract-grid">
                      <div>
                        <span>Platforms</span>
                        <strong>
                          {selectedEmail.platforms.join(", ") ||
                            "Not specified"}
                        </strong>
                      </div>

                      <div>
                        <span>Usage rights</span>
                        <strong>
                          {selectedEmail.usageRights || "Not specified"}
                        </strong>
                      </div>

                      <div>
                        <span>Exclusivity</span>
                        <strong>
                          {selectedEmail.exclusivityTerms || "Not specified"}
                        </strong>
                      </div>

                      <div>
                        <span>Payment</span>
                        <strong>
                          {selectedEmail.paymentTerms || "Not specified"}
                        </strong>
                      </div>

                      <div>
                        <span>Deadlines</span>
                        <strong>
                          {selectedEmail.deadlines.join(", ") ||
                            "Not specified"}
                        </strong>
                      </div>
                    </div>
                  </div>

                  {selectedEmail.missingInformation.length > 0 && (
                    <div className="missing-info-section">
                      <span className="analysis-label">
                        INFORMATION TO CONFIRM
                      </span>

                      <div className="analysis-item-list">
                        {selectedEmail.missingInformation.map((item) => (
                          <div key={item}>
                            <span className="list-dot" />
                            {item}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {selectedEmail.riskReasons.length > 0 && (
                    <div className="risk-reasons-section">
                      <span className="analysis-label">RISK FACTORS</span>

                      <div className="analysis-item-list">
                        {selectedEmail.riskReasons.map((item) => (
                          <div key={item}>
                            <ShieldAlert size={14} />
                            {item}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  <div className="recommendation">
                    <div className="recommendation-title">
                      <Sparkles size={14} />
                      Recommended next step
                    </div>

                    <p>{selectedEmail.recommendation}</p>
                  </div>
                </div>

                {selectedEmail.risk === "High" && (
                  <div className="warning-banner">
                    <ShieldAlert size={17} />
                    <span>
                      Potentially suspicious email. Do not share credentials or
                      financial information.
                    </span>
                  </div>
                )}

                <div className="reply-section">
                  {!showReply ? (
                    <button
                      className="draft-reply-button"
                      onClick={() => {
                        setReplyText(selectedEmail.reply);
                        setShowReply(true);
                      }}
                      disabled={!selectedEmail.reply}
                    >
                      <Sparkles size={16} />
                      Review suggested reply
                      <ArrowUpRight size={15} />
                    </button>
                  ) : (
                    <div className="reply-editor">
                      <div className="reply-editor-header">
                        <span>
                          <Sparkles size={15} /> Suggested reply
                        </span>

                        <span className="approval-label">
                          Requires your approval
                        </span>
                      </div>

                      <textarea
                        value={replyText}
                        onChange={(event) => setReplyText(event.target.value)}
                        rows={7}
                      />

                      <div className="reply-actions">
                        <button
                          className="secondary-button"
                          onClick={() => setShowReply(false)}
                        >
                          Cancel
                        </button>

                        <button
                          className="primary-button"
                          onClick={() => setShowReply(false)}
                        >
                          <Check size={15} /> Save draft
                        </button>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </section>
          ) : (
            <section className="detail-panel empty-detail">
              <Inbox size={32} />
              <h2>{loading ? "Loading inbox..." : "Select a message"}</h2>
              <p>
                {loading
                  ? "Fetching your messages from the backend."
                  : "Choose an email to view its details and AI analysis."}
              </p>
            </section>
          )}
        </div>
        )}
      </main>
    </div>
  );
}

export default App;

