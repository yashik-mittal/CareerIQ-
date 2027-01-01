
import CareerRoadmap from "./CareerRoadmap";
import SkillCategoryPanel from "./SkillCategoryPanel";
import AuthScreen from "./AuthScreen";
import ProfileSettings from "./ProfileSettings";

import {
  analyzeResume,
  downloadResumeReport,
  saveAnalysisHistory,
  getAnalysisHistory,
  deleteAnalysisHistory,
  getCurrentUser,
  logoutUser,
} from "./services/api";

import { useEffect, useRef, useState } from "react";
import gsap from "gsap";

import {
  LayoutDashboard,
  FileText,
  BrainCircuit,
  BriefcaseBusiness,
  Route,
  Bell,
  Search,
  UploadCloud,
  ArrowUpRight,
  Sparkles,
  ChevronRight,
  ChartNoAxesCombined,
  Settings,
  CircleHelp,
  Menu,
  X,
  CheckCircle2,
  Target,
  Download,
  History,
  Trash2,
  RefreshCw,
  Eye,
  LogOut,
} from "lucide-react";

import "./App.css";

const navigation = [
  { name: "Dashboard", icon: LayoutDashboard },
  { name: "Resume Analyzer", icon: FileText },
  { name: "Skill Intelligence", icon: BrainCircuit },
  { name: "Job Matches", icon: BriefcaseBusiness },
  { name: "Career Roadmap", icon: Route },
  { name: "Resume History", icon: History },
];

const roleDetails = {
  "Data Analyst": {
    description:
      "Transform data into insights that help businesses make better decisions.",
    icon: ChartNoAxesCombined,
    iconClass: "data-icon",
  },

  "Java Developer": {
    description:
      "Build reliable applications, backend services and software systems.",
    icon: BriefcaseBusiness,
    iconClass: "java-icon",
  },

  "ML Engineer": {
    description:
      "Create intelligent systems using data, algorithms and machine learning.",
    icon: BrainCircuit,
    iconClass: "ml-icon",
  },

  "Machine Learning Engineer": {
    description:
      "Develop intelligent applications using machine learning algorithms.",
    icon: BrainCircuit,
    iconClass: "ml-icon",
  },
};

function App() {
  const [activePage, setActivePage] = useState("Dashboard");
  const [selectedFile, setSelectedFile] = useState(null);
  const [mobileOpen, setMobileOpen] = useState(false);

  // AUTHENTICATED USER
  const [currentUser, setCurrentUser] = useState(() => getCurrentUser());

  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);

  const [isDownloadingReport, setIsDownloadingReport] = useState(false);
  const [reportMessage, setReportMessage] = useState("");
  const [reportError, setReportError] = useState("");

  const [historyRecords, setHistoryRecords] = useState([]);
  const [isLoadingHistory, setIsLoadingHistory] = useState(false);
  const [historyError, setHistoryError] = useState("");
  const [historyMessage, setHistoryMessage] = useState("");
  const [historySaveMessage, setHistorySaveMessage] = useState("");
  const [deletingHistoryId, setDeletingHistoryId] = useState(null);

  const [dashboardStats, setDashboardStats] = useState({
    totalSkills: 0,
    resumeStatus: "Not Analyzed",
    fileName: "No resume uploaded",
  });

  const [errorMessage, setErrorMessage] = useState("");

  const dashboardRef = useRef(null);

  // LOAD HISTORY FROM MYSQL
  async function loadHistory() {
    setIsLoadingHistory(true);
    setHistoryError("");
    setHistoryMessage("");

    try {
      const records = await getAnalysisHistory();
      setHistoryRecords(Array.isArray(records) ? records : []);
    } catch (error) {
      console.error("History loading error:", error);
      setHistoryError(error.message || "Unable to load resume history.");
    } finally {
      setIsLoadingHistory(false);
    }
  }

  // LOAD HISTORY ONLY AFTER LOGIN
  useEffect(() => {
    if (currentUser) {
      loadHistory();
    } else {
      setHistoryRecords([]);
    }
  }, [currentUser]);

  // GSAP ANIMATIONS
  useEffect(() => {
    const ctx = gsap.context(() => {
      gsap.from(".sidebar", {
        x: -35,
        opacity: 0,
        duration: 0.8,
        ease: "power3.out",
      });

      gsap.from(".topbar, .welcome-card", {
        y: 25,
        opacity: 0,
        duration: 0.8,
        stagger: 0.15,
        ease: "power3.out",
        delay: 0.15,
      });

      gsap.from(".stat-card, .glass-panel, .career-card", {
        y: 30,
        opacity: 0,
        duration: 0.7,
        stagger: 0.1,
        ease: "power3.out",
        delay: 0.35,
      });
    }, dashboardRef);

    return () => ctx.revert();
  }, [activePage, analysisResult, historyRecords]);

  // GET USER INITIALS
  function getUserInitials(name = "User") {
    return name
      .trim()
      .split(/\s+/)
      .slice(0, 2)
      .map((part) => part.charAt(0).toUpperCase())
      .join("");
  }

  // LOGOUT
  function handleLogout() {
    logoutUser();

    setCurrentUser(null);
    setHistoryRecords([]);
    setAnalysisResult(null);
    setSelectedFile(null);

    setDashboardStats({
      totalSkills: 0,
      resumeStatus: "Not Analyzed",
      fileName: "No resume uploaded",
    });

    setActivePage("Dashboard");
    setMobileOpen(false);

    setErrorMessage("");
    setHistoryError("");
    setHistoryMessage("");
    setHistorySaveMessage("");
    setReportMessage("");
    setReportError("");
  }

  // NAVIGATION HANDLER
  function handleNavigation(page) {
    setActivePage(page);
    setMobileOpen(false);

    if (page === "Resume History") {
      loadHistory();
    }
  }

  // FILE VALIDATION
  function handleFileChange(event) {
    const file = event.target.files?.[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      alert("Please select a PDF file.");
      event.target.value = "";
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      alert("File size must be less than 5 MB.");
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
    setErrorMessage("");
    setAnalysisResult(null);
    setReportMessage("");
    setReportError("");
    setHistorySaveMessage("");
  }

  // ANALYZE RESUME AND SAVE TO MYSQL
  async function handleAnalyzeResume() {
    if (!selectedFile) {
      setErrorMessage("Please select a PDF resume first.");
      return;
    }

    setIsAnalyzing(true);
    setErrorMessage("");
    setAnalysisResult(null);
    setReportMessage("");
    setReportError("");
    setHistorySaveMessage("");

    try {
      const result = await analyzeResume(selectedFile);

      setAnalysisResult(result);

      setDashboardStats({
        totalSkills: result.total_skills || 0,
        resumeStatus: result.status || "Analyzed",
        fileName: result.filename || selectedFile.name,
      });

      console.log("Resume Analysis Result:", result);
      console.log("Career Recommendations:", result.career_recommendations);
      console.log("Learning Recommendations:", result.learning_recommendations);
      console.log("Roadmap Summary:", result.roadmap_summary);

      // SAVE ANALYSIS TO MYSQL
      try {
        const savedRecord = await saveAnalysisHistory(result);

        setHistoryRecords((previousRecords) => [
          savedRecord,
          ...previousRecords.filter(
            (record) => record.id !== savedRecord.id
          ),
        ]);

        setHistorySaveMessage(
          "Analysis saved successfully to history."
        );
      } catch (saveError) {
        console.error("History saving error:", saveError);

        setHistorySaveMessage(
          "Analysis completed, but could not be saved to history."
        );
      }
    } catch (error) {
      console.error("Resume analysis error:", error);

      setErrorMessage(
        error.message || "Something went wrong during analysis."
      );
    } finally {
      setIsAnalyzing(false);
    }
  }

  // DOWNLOAD PDF REPORT
  async function handleDownloadReport() {
    if (!analysisResult) {
      setReportError("Please analyze your resume first.");
      return;
    }

    setIsDownloadingReport(true);
    setReportMessage("");
    setReportError("");

    try {
      await downloadResumeReport(analysisResult);

      setReportMessage(
        "Your PDF report has been downloaded successfully."
      );
    } catch (error) {
      console.error("PDF report download error:", error);

      setReportError(
        error.message || "Unable to generate the PDF report."
      );
    } finally {
      setIsDownloadingReport(false);
    }
  }

  // OPEN A PREVIOUS ANALYSIS
  function handleViewHistory(record) {
    try {
      const savedAnalysis =
        typeof record.analysisResult === "string"
          ? JSON.parse(record.analysisResult)
          : record.analysisResult;

      if (!savedAnalysis) {
        throw new Error("Saved analysis data is unavailable.");
      }

      setAnalysisResult(savedAnalysis);
      setSelectedFile(null);

      setDashboardStats({
        totalSkills: record.totalSkills || savedAnalysis.total_skills || 0,
        resumeStatus: "Previously Analyzed",
        fileName: record.filename || savedAnalysis.filename || "Resume",
      });

      setHistorySaveMessage("");
      setErrorMessage("");
      setReportMessage("");
      setReportError("");

      setActivePage("Resume Analyzer");
    } catch (error) {
      console.error("Unable to open saved analysis:", error);

      setHistoryError(
        error.message || "Unable to open this saved analysis."
      );
    }
  }

  // DELETE A HISTORY RECORD
  async function handleDeleteHistory(id) {
    const shouldDelete = window.confirm(
      "Are you sure you want to delete this resume analysis?"
    );

    if (!shouldDelete) return;

    setDeletingHistoryId(id);
    setHistoryError("");
    setHistoryMessage("");

    try {
      await deleteAnalysisHistory(id);

      setHistoryRecords((previousRecords) =>
        previousRecords.filter((record) => record.id !== id)
      );

      setHistoryMessage("Resume analysis deleted successfully.");
    } catch (error) {
      console.error("History deletion error:", error);

      setHistoryError(
        error.message || "Unable to delete this history record."
      );
    } finally {
      setDeletingHistoryId(null);
    }
  }

  // CAREER RECOMMENDATIONS
  const careerRecommendations =
    analysisResult?.career_recommendations || [];

  const bestMatchRole =
    analysisResult?.best_match?.job_role ||
    careerRecommendations[0]?.job_role;

  function getRoleDetails(roleName) {
    return (
      roleDetails[roleName] || {
        description: `Explore opportunities and develop the skills required for a career in ${roleName}.`,
        icon: Target,
        iconClass: "data-icon",
      }
    );
  }

  // FORMAT DATE
  function formatHistoryDate(dateValue) {
    if (!dateValue) return "Date unavailable";

    const date = new Date(dateValue);

    if (Number.isNaN(date.getTime())) {
      return "Date unavailable";
    }

    return date.toLocaleString();
  }

  // SHOW LOGIN / REGISTER BEFORE DASHBOARD
  if (!currentUser) {
    return (
      <AuthScreen
        onAuthenticated={(user) => {
          setCurrentUser(user);
          setActivePage("Dashboard");
        }}
      />
    );
  }

  // MAIN UI
  return (
    <div className="app-shell" ref={dashboardRef}>
      <div className="aurora aurora-one" />
      <div className="aurora aurora-two" />
      <div className="noise-overlay" />

      {/* SIDEBAR */}
      <aside className={`sidebar ${mobileOpen ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark">
            <Sparkles size={21} />
          </div>

          <span>
            career<span className="brand-accent">iq</span>
          </span>

          <button
            className="mobile-close"
            onClick={() => setMobileOpen(false)}
          >
            <X size={20} />
          </button>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="navigation">
          {navigation.map(({ name, icon: Icon }) => (
            <button
              key={name}
              className={`nav-link ${
                activePage === name ? "nav-active" : ""
              }`}
              onClick={() => handleNavigation(name)}
            >
              <Icon size={18} strokeWidth={1.8} />
              <span>{name}</span>

              {activePage === name && (
                <span className="active-indicator" />
              )}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <button className="nav-link">
            <CircleHelp size={18} />
            <span>Help & Support</span>
          </button>

          {/* FUNCTIONAL PROFILE SETTINGS BUTTON */}
          <button
            className={`nav-link ${
              activePage === "Profile Settings" ? "nav-active" : ""
            }`}
            onClick={() => handleNavigation("Profile Settings")}
          >
            <Settings size={18} />
            <span>Profile Settings</span>

            {activePage === "Profile Settings" && (
              <span className="active-indicator" />
            )}
          </button>

          {/* DYNAMIC USER PROFILE */}
          <div className="profile-card">
            <div className="profile-avatar">
              {getUserInitials(currentUser.fullName)}
            </div>

            <div className="profile-info">
              <strong>{currentUser.fullName}</strong>
              <span>{currentUser.email}</span>
            </div>

            <button
              type="button"
              className="logout-button"
              onClick={handleLogout}
              title="Logout"
              aria-label="Logout"
            >
              <LogOut size={17} />
            </button>
          </div>
        </div>
      </aside>

      {/* MAIN AREA */}
      <main className="main-area">

        {/* TOPBAR */}
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="mobile-menu"
              onClick={() => setMobileOpen(true)}
            >
              <Menu size={22} />
            </button>

            <div>
              <div className="breadcrumb">
                Workspace <span>/</span> {activePage}
              </div>

              <h2>{activePage}</h2>
            </div>
          </div>

          <div className="topbar-actions">
            <button className="icon-button" aria-label="Search">
              <Search size={19} />
            </button>

            <button
              className="icon-button notification-button"
              aria-label="Notifications"
            >
              <Bell size={19} />
              <span />
            </button>

            <div className="top-avatar">
              {getUserInitials(currentUser.fullName)}
            </div>
          </div>
        </header>

        {/* DASHBOARD WELCOME AND STATISTICS */}
        {activePage !== "Profile Settings" && (
          <>
            <section className="welcome-card">
              <div className="welcome-content">
                <div className="welcome-tag">
                  <Sparkles size={13} />
                  YOUR CAREER, INTELLIGENTLY
                </div>

                <h1>
                  Build a career that
                  <br />
                  <span>moves you forward.</span>
                </h1>

                <p>
                  Your personal AI career companion. Understand your strengths,
                  uncover opportunities and take your next step.
                </p>

                <button
                  className="welcome-button"
                  onClick={() => setActivePage("Resume Analyzer")}
                >
                  Explore your profile
                  <ArrowUpRight size={17} />
                </button>
              </div>

              <div className="welcome-art">
                <div className="orbit orbit-one" />
                <div className="orbit orbit-two" />

                <div className="orbit-core">
                  <BrainCircuit size={54} />
                </div>

                <div className="orbit-dot dot-one" />
                <div className="orbit-dot dot-two" />
                <div className="orbit-dot dot-three" />

                <div className="floating-label label-one">
                  AI INSIGHTS
                </div>

                <div className="floating-label label-two">
                  CAREER GROWTH
                </div>
              </div>

              <div className="welcome-glow" />
            </section>

            <section className="section-heading">
              <div>
                <span className="section-eyebrow">YOUR OVERVIEW</span>
                <h3>Career at a glance</h3>
              </div>

              <span className="updated-label">
                {analysisResult
                  ? "Live analysis · Updated"
                  : "Waiting for resume analysis"}
              </span>
            </section>

            <section className="stats-grid">
              <div className="stat-card">
                <div className="stat-top">
                  <span className="stat-icon violet-icon">
                    <FileText size={19} />
                  </span>
                  <span className="stat-trend">Resume analysis</span>
                </div>

                <p>Resume status</p>

                <h2 style={{ fontSize: "22px" }}>
                  {dashboardStats.resumeStatus}
                </h2>

                <span className="stat-caption">
                  Current analysis status
                </span>
              </div>

              <div className="stat-card">
                <div className="stat-top">
                  <span className="stat-icon cyan-icon">
                    <BrainCircuit size={19} />
                  </span>
                  <span className="stat-trend">Skill portfolio</span>
                </div>

                <p>Skills identified</p>

                <h2>{dashboardStats.totalSkills}</h2>

                <span className="stat-caption">
                  Skills extracted from your resume
                </span>
              </div>

              <div className="stat-card">
                <div className="stat-top">
                  <span className="stat-icon blue-icon">
                    <FileText size={19} />
                  </span>
                  <span className="stat-trend">Uploaded file</span>
                </div>

                <p>Resume analyzed</p>

                <h2 style={{ fontSize: "17px", wordBreak: "break-word" }}>
                  {analysisResult
                    ? dashboardStats.fileName
                    : "Not uploaded"}
                </h2>

                <span className="stat-caption">
                  Current resume filename
                </span>
              </div>

              <div className="stat-card">
                <div className="stat-top">
                  <span className="stat-icon pink-icon">
                    <Sparkles size={19} />
                  </span>
                  <span className="stat-trend">Career intelligence</span>
                </div>

                <p>Analysis available</p>

                <h2 style={{ fontSize: "22px" }}>
                  {analysisResult ? "Yes" : "No"}
                </h2>

                <span className="stat-caption">
                  Resume analysis completed
                </span>
              </div>
            </section>
          </>
        )}

        {/* PROFILE SETTINGS PAGE */}
        {/* PROFILE SETTINGS PAGE */}
{activePage === "Profile Settings" ? (
  <ProfileSettings
    onProfileUpdated={(updatedName) => {
      setCurrentUser((previousUser) => {
        if (!previousUser) return previousUser;

        return {
          ...previousUser,
          fullName: updatedName,
        };
      });
    }}
  />
) : activePage === "Resume History" ? (

          /* RESUME HISTORY PAGE */
          <section
            className="glass-panel"
            style={{
              marginTop: "28px",
              padding: "28px",
              borderRadius: "20px",
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                flexWrap: "wrap",
                gap: "16px",
                marginBottom: "24px",
              }}
            >
              <div>
                <span className="section-eyebrow">
                  YOUR SAVED ANALYSES
                </span>

                <h3 style={{ marginTop: "8px" }}>
                  Resume History
                </h3>

                <p style={{ marginTop: "6px" }}>
                  View and manage your previously analyzed resumes.
                </p>
              </div>

              <button
                className="analyze-button"
                onClick={loadHistory}
                disabled={isLoadingHistory}
                style={{
                  width: "auto",
                  padding: "12px 18px",
                  gap: "8px",
                }}
              >
                <RefreshCw
                  size={16}
                  style={{
                    animation: isLoadingHistory
                      ? "spin 1s linear infinite"
                      : "none",
                  }}
                />

                {isLoadingHistory ? "Refreshing..." : "Refresh"}
              </button>
            </div>

            {historyMessage && (
              <p style={{ color: "#6ee7b7", marginBottom: "16px" }}>
                {historyMessage}
              </p>
            )}

            {historyError && (
              <div
                className="analysis-error"
                style={{ marginBottom: "16px" }}
              >
                {historyError}
              </div>
            )}

            {isLoadingHistory ? (
              <div style={{ padding: "35px 10px", textAlign: "center" }}>
                <RefreshCw size={25} />
                <p style={{ marginTop: "12px" }}>
                  Loading your resume history...
                </p>
              </div>
            ) : historyRecords.length === 0 ? (
              <div
                style={{
                  textAlign: "center",
                  padding: "45px 15px",
                }}
              >
                <History size={38} style={{ opacity: 0.6 }} />

                <h3 style={{ marginTop: "16px" }}>
                  No resume history yet
                </h3>

                <p style={{ marginTop: "8px" }}>
                  Analyze your first resume and it will appear here.
                </p>

                <button
                  className="analyze-button"
                  style={{
                    width: "auto",
                    margin: "22px auto 0",
                    padding: "12px 20px",
                  }}
                  onClick={() => setActivePage("Resume Analyzer")}
                >
                  Analyze Resume
                  <ArrowUpRight size={16} />
                </button>
              </div>
            ) : (
              <div style={{ display: "grid", gap: "15px" }}>
                {historyRecords.map((record) => (
                  <div
                    key={record.id}
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "center",
                      flexWrap: "wrap",
                      gap: "18px",
                      padding: "20px",
                      borderRadius: "14px",
                      background: "rgba(255,255,255,0.035)",
                      border: "1px solid rgba(255,255,255,0.09)",
                    }}
                  >
                    <div style={{ minWidth: "180px", flex: "1" }}>
                      <div
                        style={{
                          display: "flex",
                          alignItems: "center",
                          gap: "10px",
                        }}
                      >
                        <FileText size={20} />

                        <strong style={{ wordBreak: "break-word" }}>
                          {record.filename || "Untitled resume"}
                        </strong>
                      </div>

                      <p
                        style={{
                          fontSize: "13px",
                          marginTop: "9px",
                          opacity: 0.7,
                        }}
                      >
                        Analyzed: {formatHistoryDate(record.analyzedAt)}
                      </p>

                      <div
                        style={{
                          display: "flex",
                          flexWrap: "wrap",
                          gap: "18px",
                          marginTop: "12px",
                          fontSize: "13px",
                        }}
                      >
                        <span>
                          <strong>{record.totalSkills ?? 0}</strong> skills
                        </span>

                        <span>
                          <strong>
                            {record.bestMatchRole || "Not available"}
                          </strong>
                        </span>

                        <span>
                          <strong>
                            {record.matchPercentage != null
                              ? `${Number(record.matchPercentage).toFixed(2)}%`
                              : "N/A"}
                          </strong>{" "}
                          match
                        </span>
                      </div>
                    </div>

                    <div
                      style={{
                        display: "flex",
                        gap: "10px",
                        flexWrap: "wrap",
                      }}
                    >
                      <button
                        className="analyze-button"
                        onClick={() => handleViewHistory(record)}
                        style={{
                          width: "auto",
                          padding: "10px 15px",
                          gap: "7px",
                        }}
                      >
                        <Eye size={15} />
                        View
                      </button>

                      <button
                        className="analyze-button"
                        onClick={() => handleDeleteHistory(record.id)}
                        disabled={deletingHistoryId === record.id}
                        style={{
                          width: "auto",
                          padding: "10px 15px",
                          gap: "7px",
                          background: "rgba(239,68,68,0.13)",
                          border: "1px solid rgba(239,68,68,0.25)",
                          opacity:
                            deletingHistoryId === record.id ? 0.6 : 1,
                        }}
                      >
                        <Trash2 size={15} />

                        {deletingHistoryId === record.id
                          ? "Deleting..."
                          : "Delete"}
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>
        ) : (
          <>
            {/* RESUME UPLOAD AND SKILLS */}
            <section className="main-grid">

              {/* UPLOAD PANEL */}
              <div className="glass-panel upload-panel">
                <div className="panel-heading">
                  <div>
                    <span className="section-eyebrow">AI POWERED</span>
                    <h3>Analyze your resume</h3>
                    <p>
                      Turn your experience into actionable career insights.
                    </p>
                  </div>

                  <div className="panel-heading-icon">
                    <UploadCloud size={21} />
                  </div>
                </div>

                <label className="drop-zone">
                  <input
                    type="file"
                    accept=".pdf,application/pdf"
                    onChange={handleFileChange}
                  />

                  <div className="upload-visual">
                    <UploadCloud size={27} />
                  </div>

                  <strong>Drop your resume here</strong>

                  <span>
                    or <u>browse files</u> from your device
                  </span>

                  <small>PDF format · Maximum 5 MB</small>
                </label>

                {selectedFile && (
                  <div className="file-selected">
                    <CheckCircle2 size={17} />
                    <span>{selectedFile.name}</span>
                    <small>Ready</small>
                  </div>
                )}

                <button
                  className="analyze-button"
                  onClick={handleAnalyzeResume}
                  disabled={!selectedFile || isAnalyzing}
                >
                  <Sparkles size={16} />

                  {isAnalyzing
                    ? "Analyzing Resume..."
                    : "Analyze Resume"}

                  <ArrowUpRight size={16} />
                </button>

                {errorMessage && (
                  <div className="analysis-error">
                    {errorMessage}
                  </div>
                )}

                {historySaveMessage && (
                  <p
                    style={{
                      marginTop: "12px",
                      fontSize: "13px",
                      color: historySaveMessage.includes("successfully")
                        ? "#6ee7b7"
                        : "#fbbf24",
                    }}
                  >
                    {historySaveMessage}
                  </p>
                )}

                <div className="privacy-note">
                  Your resume is processed securely.
                </div>
              </div>

              {/* ANALYSIS RESULTS */}
              {analysisResult && (
                <div className="analysis-results">
                  <h3>Resume Analysis Results</h3>

                  <p>
                    <strong>File:</strong> {analysisResult.filename}
                  </p>

                  <p>
                    <strong>Status:</strong> {analysisResult.status}
                  </p>

                  <p>
                    <strong>Total Skills Identified:</strong>{" "}
                    {analysisResult.total_skills}
                  </p>

                  <h4>Extracted Skills</h4>

                  <div className="result-skills">
                    {analysisResult.extracted_skills?.map((skill) => (
                      <span key={skill}>{skill}</span>
                    ))}
                  </div>

                  {/* PDF REPORT DOWNLOAD */}
                  <div style={{ marginTop: "24px" }}>
                    <button
                      className="analyze-button"
                      onClick={handleDownloadReport}
                      disabled={isDownloadingReport}
                      style={{
                        width: "100%",
                        justifyContent: "center",
                        gap: "10px",
                        opacity: isDownloadingReport ? 0.7 : 1,
                        cursor: isDownloadingReport ? "wait" : "pointer",
                      }}
                    >
                      <Download size={17} />

                      {isDownloadingReport
                        ? "Generating PDF Report..."
                        : "Download PDF Report"}

                      {!isDownloadingReport && (
                        <ArrowUpRight size={16} />
                      )}
                    </button>

                    {reportMessage && (
                      <div
                        style={{
                          marginTop: "12px",
                          color: "#6ee7b7",
                          fontSize: "13px",
                        }}
                      >
                        <CheckCircle2
                          size={15}
                          style={{
                            display: "inline",
                            verticalAlign: "middle",
                            marginRight: "6px",
                          }}
                        />
                        {reportMessage}
                      </div>
                    )}

                    {reportError && (
                      <div
                        className="analysis-error"
                        style={{ marginTop: "12px" }}
                      >
                        {reportError}
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* SKILLS PANEL */}
              <div className="glass-panel skills-panel">
                <div className="panel-heading">
                  <div>
                    <span className="section-eyebrow">
                      SKILL INTELLIGENCE
                    </span>

                    <h3>Your skill landscape</h3>

                    <p>
                      A snapshot of your strongest skills.
                    </p>
                  </div>

                  <button className="subtle-icon-button">
                    <ArrowUpRight size={18} />
                  </button>
                </div>

                <div className="skills-list">
                  {analysisResult?.extracted_skills?.length > 0 ? (
                    <div className="result-skills">
                      {analysisResult.extracted_skills.map((skill) => (
                        <span key={skill}>{skill}</span>
                      ))}
                    </div>
                  ) : (
                    <p className="stat-caption">
                      Upload and analyze your resume to discover your skills.
                    </p>
                  )}
                </div>

                <div className="skills-footer">
                  <span>
                    <span className="legend-dot" />
                    Extracted skills
                  </span>

                  <span>
                    {analysisResult
                      ? `${analysisResult.total_skills} skills found`
                      : "Awaiting analysis"}
                  </span>
                </div>
              </div>
            </section>

            {/* SKILL CATEGORY PANEL */}
            <SkillCategoryPanel
              categorizedSkills={analysisResult?.categorized_skills}
            />

            {/* CAREER ROADMAP OR RECOMMENDATIONS */}
            {activePage === "Career Roadmap" ? (
              <CareerRoadmap
                recommendations={
                  analysisResult?.learning_recommendations || []
                }
                summary={analysisResult?.roadmap_summary || {}}
              />
            ) : (
              <>
                <section className="section-heading career-heading">
                  <div>
                    <span className="section-eyebrow">
                      DISCOVER OPPORTUNITIES
                    </span>

                    <h3>Career paths for you</h3>
                  </div>

                  <button
                    className="view-all"
                    onClick={() => setActivePage("Job Matches")}
                  >
                    Explore all
                    <ArrowUpRight size={15} />
                  </button>
                </section>

                <section className="career-grid">
                  {careerRecommendations.length > 0 ? (
                    careerRecommendations.map((recommendation) => {
                      const roleName = recommendation.job_role;
                      const details = getRoleDetails(roleName);
                      const RoleIcon = details.icon;
                      const isBestMatch = roleName === bestMatchRole;

                      return (
                        <div className="career-card" key={roleName}>
                          <div className="career-card-top">
                            <div className={`career-icon ${details.iconClass}`}>
                              <RoleIcon size={22} />
                            </div>

                            <span className="match-pill">
                              {Number(
                                recommendation.match_percentage || 0
                              ).toFixed(2)}% match
                            </span>
                          </div>

                          {isBestMatch && (
                            <div className="best-match-label">
                              <Sparkles size={13} />
                              Best Match
                            </div>
                          )}

                          <h4>{roleName}</h4>
                          <p>{details.description}</p>

                          <div className="career-skill-section">
                            <strong>
                              <CheckCircle2 size={14} />
                              Matched Skills
                            </strong>

                            <div className="career-tags">
                              {recommendation.matched_skills?.length > 0 ? (
                                recommendation.matched_skills.map((skill) => (
                                  <span key={skill}>{skill}</span>
                                ))
                              ) : (
                                <span>No matched skills yet</span>
                              )}
                            </div>
                          </div>

                          <div className="career-skill-section missing-skills">
                            <strong>
                              <Target size={14} />
                              Skills to Improve
                            </strong>

                            <div className="career-tags">
                              {recommendation.missing_skills?.length > 0 ? (
                                recommendation.missing_skills.map((skill) => (
                                  <span key={skill}>{skill}</span>
                                ))
                              ) : (
                                <span>All listed skills matched!</span>
                              )}
                            </div>
                          </div>

                          <button
                            onClick={() => setActivePage("Career Roadmap")}
                          >
                            View learning roadmap
                            <ChevronRight size={16} />
                          </button>
                        </div>
                      );
                    })
                  ) : (
                    <div className="career-empty glass-panel">
                      <div className="career-empty-icon">
                        <BriefcaseBusiness size={27} />
                      </div>

                      <h3>No career recommendations yet</h3>

                      <p>
                        Upload and analyze your resume to discover job roles
                        that match your skills.
                      </p>
                    </div>
                  )}
                </section>
              </>
            )}
          </>
        )}

        {/* FOOTER */}
        <footer className="footer">
          <span>
            CAREERIQ
            <span className="footer-dot">✦</span>
            INTELLIGENCE FOR WHAT'S NEXT
          </span>

          <span>Made for your next chapter.</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
