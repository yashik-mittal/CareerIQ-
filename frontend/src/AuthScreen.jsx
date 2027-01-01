
import { useState } from "react";
import { BrainCircuit, Sparkles, ArrowRight, LockKeyhole, Mail, UserRound } from "lucide-react";
import { loginUser, registerUser } from "./services/api";

function AuthScreen({ onAuthenticated }) {
  const [mode, setMode] = useState("login");
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  const isRegister = mode === "register";

  async function handleSubmit(event) {
    event.preventDefault();

    setErrorMessage("");
    setSuccessMessage("");

    if (isRegister && password !== confirmPassword) {
      setErrorMessage("Passwords do not match.");
      return;
    }

    if (password.length < 8) {
      setErrorMessage("Password must contain at least 8 characters.");
      return;
    }

    setIsSubmitting(true);

    try {
      if (isRegister) {
        await registerUser({
          fullName,
          email,
          password,
        });

        setMode("login");
        setPassword("");
        setConfirmPassword("");
        setSuccessMessage("Account created successfully. Please log in.");
      } else {
        const result = await loginUser({
          email,
          password,
        });

        onAuthenticated(result.user);
      }
    } catch (error) {
      setErrorMessage(error.message || "Something went wrong.");
    } finally {
      setIsSubmitting(false);
    }
  }

  function switchMode(nextMode) {
    setMode(nextMode);
    setErrorMessage("");
    setSuccessMessage("");
    setPassword("");
    setConfirmPassword("");
  }

  return (
    <div className="auth-shell">
      <div className="aurora aurora-one" />
      <div className="aurora aurora-two" />
      <div className="noise-overlay" />

      <div className="auth-layout">
        <section className="auth-brand-panel">
          <div className="auth-brand">
            <div className="brand-mark">
              <Sparkles size={21} />
            </div>
            <span>
              career<span className="brand-accent">iq</span>
            </span>
          </div>

          <div className="auth-hero">
            <span className="welcome-tag">
              <Sparkles size={13} />
              YOUR CAREER, INTELLIGENTLY
            </span>

            <h1>
              Your next chapter
              <br />
              starts <span>here.</span>
            </h1>

            <p>
              Understand your skills, discover career opportunities,
              and build a roadmap towards your professional goals.
            </p>

            <div className="auth-feature">
              <div><BrainCircuit size={20} /></div>
              <span>
                <strong>AI-powered career insights</strong>
                <small>Turn your resume into actionable intelligence.</small>
              </span>
            </div>

            <div className="auth-feature">
              <div><LockKeyhole size={20} /></div>
              <span>
                <strong>Your personal workspace</strong>
                <small>Keep your resume analyses connected to your account.</small>
              </span>
            </div>
          </div>

          <div className="auth-footer">
            CAREERIQ ✦ INTELLIGENCE FOR WHAT'S NEXT
          </div>
        </section>

        <section className="auth-form-panel">
          <div className="auth-form-card">
            <div className="auth-form-icon">
              <BrainCircuit size={25} />
            </div>

            <span className="section-eyebrow">
              {isRegister ? "CREATE YOUR ACCOUNT" : "WELCOME BACK"}
            </span>

            <h2>
              {isRegister ? "Join CareerIQ" : "Sign in to CareerIQ"}
            </h2>

            <p className="auth-subtitle">
              {isRegister
                ? "Create your account to start your career journey."
                : "Enter your details to access your career workspace."}
            </p>

            <div className="auth-tabs">
              <button
                type="button"
                className={!isRegister ? "auth-tab active" : "auth-tab"}
                onClick={() => switchMode("login")}
              >
                Login
              </button>

              <button
                type="button"
                className={isRegister ? "auth-tab active" : "auth-tab"}
                onClick={() => switchMode("register")}
              >
                Register
              </button>
            </div>

            <form onSubmit={handleSubmit} className="auth-form">
              {isRegister && (
                <label className="auth-field">
                  <span>Full name</span>
                  <div className="auth-input-wrap">
                    <UserRound size={17} />
                    <input
                      type="text"
                      placeholder="Enter your full name"
                      value={fullName}
                      onChange={(event) => setFullName(event.target.value)}
                      required
                      autoComplete="name"
                    />
                  </div>
                </label>
              )}

              <label className="auth-field">
                <span>Email address</span>
                <div className="auth-input-wrap">
                  <Mail size={17} />
                  <input
                    type="email"
                    placeholder="you@example.com"
                    value={email}
                    onChange={(event) => setEmail(event.target.value)}
                    required
                    autoComplete="email"
                  />
                </div>
              </label>

              <label className="auth-field">
                <span>Password</span>
                <div className="auth-input-wrap">
                  <LockKeyhole size={17} />
                  <input
                    type="password"
                    placeholder="Minimum 8 characters"
                    value={password}
                    onChange={(event) => setPassword(event.target.value)}
                    required
                    minLength={8}
                    autoComplete={isRegister ? "new-password" : "current-password"}
                  />
                </div>
              </label>

              {isRegister && (
                <label className="auth-field">
                  <span>Confirm password</span>
                  <div className="auth-input-wrap">
                    <LockKeyhole size={17} />
                    <input
                      type="password"
                      placeholder="Re-enter your password"
                      value={confirmPassword}
                      onChange={(event) => setConfirmPassword(event.target.value)}
                      required
                      minLength={8}
                      autoComplete="new-password"
                    />
                  </div>
                </label>
              )}

              {errorMessage && (
                <div className="auth-error">{errorMessage}</div>
              )}

              {successMessage && (
                <div className="auth-success">{successMessage}</div>
              )}

              <button
                type="submit"
                className="auth-submit"
                disabled={isSubmitting}
              >
                {isSubmitting
                  ? "Please wait..."
                  : isRegister
                    ? "Create account"
                    : "Sign in"}

                {!isSubmitting && <ArrowRight size={17} />}
              </button>
            </form>

            <p className="auth-switch">
              {isRegister
                ? "Already have an account?"
                : "New to CareerIQ?"}{" "}
              <button
                type="button"
                onClick={() => switchMode(isRegister ? "login" : "register")}
              >
                {isRegister ? "Login" : "Create an account"}
              </button>
            </p>
          </div>
        </section>
      </div>
    </div>
  );
}

export default AuthScreen;
