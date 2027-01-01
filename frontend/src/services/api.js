
const API_BASE_URL = "/api";
const AUTH_STORAGE_KEY = "careeriq_auth";

// AUTHENTICATION HELPERS

export function getAuthSession() {
  try {
    const storedSession = localStorage.getItem(AUTH_STORAGE_KEY);
    return storedSession ? JSON.parse(storedSession) : null;
  } catch {
    return null;
  }
}

export function getCurrentUser() {
  const session = getAuthSession();
  return session?.user || null;
}

export function getAuthToken() {
  const session = getAuthSession();
  return session?.token || null;
}

export function logoutUser() {
  localStorage.removeItem(AUTH_STORAGE_KEY);
}

function saveAuthSession(response) {
  if (!response?.token) {
    throw new Error("Login response did not contain an authentication token.");
  }

  const session = {
    token: response.token,
    user: {
      userId: response.userId,
      fullName: response.fullName,
      email: response.email,
    },
  };

  localStorage.setItem(AUTH_STORAGE_KEY, JSON.stringify(session));
  return session.user;
}

async function authFetch(url, options = {}) {
  const headers = new Headers(options.headers || {});
  const token = getAuthToken();

  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  if (
    options.body &&
    !(options.body instanceof FormData) &&
    !headers.has("Content-Type")
  ) {
    headers.set("Content-Type", "application/json");
  }

  return fetch(url, { ...options, headers });
}

async function readError(response, fallbackMessage) {
  try {
    const result = await response.json();
    return result.detail || result.message || fallbackMessage;
  } catch {
    return fallbackMessage;
  }
}

// REGISTRATION

export async function registerUser(userData) {
  const response = await fetch(`${API_BASE_URL}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      fullName: userData.fullName,
      email: userData.email,
      password: userData.password,
    }),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message || "Registration failed.");
  }

  return result;
}

// LOGIN

export async function loginUser(credentials) {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      email: credentials.email,
      password: credentials.password,
    }),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message || "Login failed.");
  }

  const user = saveAuthSession(result);
  return { ...result, user };
}

// RESUME ANALYSIS

export async function analyzeResume(file) {
  if (!file) {
    throw new Error("Please select a resume first.");
  }

  const formData = new FormData();
  formData.append("file", file);

  const response = await authFetch(`${API_BASE_URL}/analyze-resume`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error(
      await readError(response, "Resume analysis failed.")
    );
  }

  return response.json();
}

// BACKEND HEALTH

export async function checkBackendHealth() {
  const response = await authFetch(`${API_BASE_URL}/health`);

  if (!response.ok) {
    throw new Error("Backend connection failed.");
  }

  return response.json();
}

// DOWNLOAD RESUME REPORT

export async function downloadResumeReport(analysisData) {
  if (!analysisData) {
    throw new Error("Please analyze your resume first.");
  }

  const response = await authFetch(`${API_BASE_URL}/download-report`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(analysisData),
  });

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to generate the PDF report.")
    );
  }

  const pdfBlob = await response.blob();

  if (pdfBlob.size === 0) {
    throw new Error("The generated PDF is empty.");
  }

  const downloadUrl = window.URL.createObjectURL(pdfBlob);
  const link = document.createElement("a");

  link.href = downloadUrl;
  link.download = "career_intelligence_report.pdf";

  document.body.appendChild(link);
  link.click();
  link.remove();

  window.URL.revokeObjectURL(downloadUrl);

  return true;
}

// RESUME HISTORY

export async function saveAnalysisHistory(analysisData) {
  if (!analysisData) {
    throw new Error("No analysis data available to save.");
  }

  const response = await authFetch(`${API_BASE_URL}/history`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(analysisData),
  });

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to save analysis history.")
    );
  }

  return response.json();
}

export async function getAnalysisHistory() {
  const response = await authFetch(`${API_BASE_URL}/history`);

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to load resume history.")
    );
  }

  return response.json();
}

export async function deleteAnalysisHistory(id) {
  if (!id) {
    throw new Error("A valid history record ID is required.");
  }

  const response = await authFetch(`${API_BASE_URL}/history/${id}`, {
    method: "DELETE",
  });

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to delete this history record.")
    );
  }

  return true;
}

// PROFILE MANAGEMENT

export async function getUserProfile() {
  const response = await authFetch(`${API_BASE_URL}/profile`);

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to load your profile.")
    );
  }

  return response.json();
}

export async function updateUserProfile(fullName) {
  const response = await authFetch(`${API_BASE_URL}/profile`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ fullName }),
  });

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to update your profile.")
    );
  }

  const result = await response.json();

  // Keep the locally stored user name in sync with the backend.
  const session = getAuthSession();

  if (session?.user) {
    session.user.fullName = result.fullName || fullName;
    localStorage.setItem(AUTH_STORAGE_KEY, JSON.stringify(session));
  }

  return result;
}

export async function changeUserPassword(passwordData) {
  const response = await authFetch(
    `${API_BASE_URL}/profile/change-password`,
    {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        currentPassword: passwordData.currentPassword,
        newPassword: passwordData.newPassword,
        confirmPassword: passwordData.confirmPassword,
      }),
    }
  );

  if (!response.ok) {
    throw new Error(
      await readError(response, "Unable to change your password.")
    );
  }

  return response.json();
}
