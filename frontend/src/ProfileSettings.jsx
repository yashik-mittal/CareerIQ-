
import { useEffect, useState } from "react";
import {
  UserRound,
  Mail,
  CalendarDays,
  LockKeyhole,
  Save,
  Pencil,
  X,
  Eye,
  EyeOff,
  ShieldCheck,
  RefreshCw,
  CheckCircle2,
  AlertCircle,
} from "lucide-react";

import {
  getUserProfile,
  updateUserProfile,
  changeUserPassword,
} from "./services/api";

function ProfileSettings({ onProfileUpdated }) {
  const [profile, setProfile] = useState(null);
  const [fullName, setFullName] = useState("");
  const [isEditing, setIsEditing] = useState(false);

  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  const [showCurrentPassword, setShowCurrentPassword] = useState(false);
  const [showNewPassword, setShowNewPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const [loading, setLoading] = useState(true);
  const [savingProfile, setSavingProfile] = useState(false);
  const [savingPassword, setSavingPassword] = useState(false);

  const [profileMessage, setProfileMessage] = useState("");
  const [profileError, setProfileError] = useState("");
  const [passwordMessage, setPasswordMessage] = useState("");
  const [passwordError, setPasswordError] = useState("");

  async function loadProfile() {
    try {
      setLoading(true);
      setProfileError("");

      const result = await getUserProfile();

      setProfile(result);
      setFullName(result.fullName || "");
    } catch (error) {
      setProfileError(error.message || "Unable to load profile.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadProfile();
  }, []);

  async function handleProfileSave(event) {
    event.preventDefault();

    const cleanedName = fullName.trim();

    if (cleanedName.length < 2 || cleanedName.length > 100) {
      setProfileError("Name must contain between 2 and 100 characters.");
      return;
    }

    try {
      setSavingProfile(true);
      setProfileError("");
      setProfileMessage("");

      const result = await updateUserProfile(cleanedName);

      setProfile((previous) => ({
        ...previous,
        ...result,
        fullName: result.fullName || cleanedName,
      }));

      setFullName(result.fullName || cleanedName);
      setIsEditing(false);
      setProfileMessage("Your profile has been updated successfully.");

      if (onProfileUpdated) {
        onProfileUpdated(result.fullName || cleanedName);
      }
    } catch (error) {
      setProfileError(error.message || "Unable to update profile.");
    } finally {
      setSavingProfile(false);
    }
  }

  async function handlePasswordChange(event) {
    event.preventDefault();

    setPasswordError("");
    setPasswordMessage("");

    if (!currentPassword || !newPassword || !confirmPassword) {
      setPasswordError("Please fill in all password fields.");
      return;
    }

    if (newPassword.length < 8) {
      setPasswordError("New password must contain at least 8 characters.");
      return;
    }

    if (newPassword !== confirmPassword) {
      setPasswordError("New password and confirmation do not match.");
      return;
    }

    if (currentPassword === newPassword) {
      setPasswordError("New password must be different from the current password.");
      return;
    }

    try {
      setSavingPassword(true);

      await changeUserPassword({
        currentPassword,
        newPassword,
        confirmPassword,
      });

      setCurrentPassword("");
      setNewPassword("");
      setConfirmPassword("");
      setPasswordMessage("Your password has been changed successfully.");
    } catch (error) {
      setPasswordError(error.message || "Unable to change password.");
    } finally {
      setSavingPassword(false);
    }
  }

  function formatDate(value) {
    if (!value) return "Not available";

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
      return "Not available";
    }

    return date.toLocaleDateString("en-IN", {
      day: "numeric",
      month: "long",
      year: "numeric",
    });
  }

  if (loading) {
    return (
      <div className="profile-loading">
        <RefreshCw size={22} className="profile-spinner" />
        <p>Loading your profile...</p>
      </div>
    );
  }

  if (profileError && !profile) {
    return (
      <div className="profile-load-error">
        <AlertCircle size={22} />
        <p>{profileError}</p>
        <button type="button" onClick={loadProfile}>
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="profile-settings">
      <div className="profile-page-heading">
        <div>
          <span className="section-eyebrow">ACCOUNT MANAGEMENT</span>
          <h2>Profile Settings</h2>
          <p>Manage your personal information and account security.</p>
        </div>

        <div className="profile-heading-icon">
          <UserRound size={25} />
        </div>
      </div>

      {/* PERSONAL INFORMATION */}

      <section className="profile-card">
        <div className="profile-card-heading">
          <div className="profile-section-icon">
            <UserRound size={20} />
          </div>

          <div>
            <h3>Personal Information</h3>
            <p>Update the personal details associated with your account.</p>
          </div>

          {!isEditing && (
            <button
              type="button"
              className="profile-edit-btn"
              onClick={() => {
                setFullName(profile?.fullName || "");
                setProfileError("");
                setProfileMessage("");
                setIsEditing(true);
              }}
            >
              <Pencil size={14} />
              Edit Profile
            </button>
          )}
        </div>

        {profileMessage && (
          <div className="profile-alert profile-alert-success">
            <CheckCircle2 size={17} />
            {profileMessage}
          </div>
        )}

        {profileError && (
          <div className="profile-alert profile-alert-error">
            <AlertCircle size={17} />
            {profileError}
          </div>
        )}

        <form onSubmit={handleProfileSave}>
          <div className="profile-fields-grid">
            <div className="profile-field">
              <label htmlFor="profileFullName">Full Name</label>

              {isEditing ? (
                <input
                  id="profileFullName"
                  type="text"
                  value={fullName}
                  onChange={(event) => setFullName(event.target.value)}
                  maxLength={100}
                  required
                />
              ) : (
                <div className="profile-value">
                  <UserRound size={16} />
                  <span>{profile?.fullName || "Not available"}</span>
                </div>
              )}
            </div>

            <div className="profile-field">
              <label htmlFor="profileEmail">Email Address</label>

              <div className="profile-value">
                <Mail size={16} />
                <span>{profile?.email || "Not available"}</span>
              </div>

              <small>Email address cannot be changed here.</small>
            </div>

            <div className="profile-field">
              <label>Account ID</label>

              <div className="profile-value">
                <ShieldCheck size={16} />
                <span>{profile?.userId ?? "Not available"}</span>
              </div>
            </div>

            <div className="profile-field">
              <label>Member Since</label>

              <div className="profile-value">
                <CalendarDays size={16} />
                <span>{formatDate(profile?.createdAt)}</span>
              </div>
            </div>
          </div>

          {isEditing && (
            <div className="profile-form-actions">
              <button
                type="button"
                className="profile-cancel-btn"
                onClick={() => {
                  setFullName(profile?.fullName || "");
                  setIsEditing(false);
                  setProfileError("");
                }}
              >
                <X size={15} />
                Cancel
              </button>

              <button
                type="submit"
                className="profile-primary-btn"
                disabled={savingProfile}
              >
                <Save size={15} />
                {savingProfile ? "Saving..." : "Save Changes"}
              </button>
            </div>
          )}
        </form>
      </section>

      {/* CHANGE PASSWORD */}

      <section className="profile-card">
        <div className="profile-card-heading">
          <div className="profile-section-icon security-icon">
            <LockKeyhole size={20} />
          </div>

          <div>
            <h3>Change Password</h3>
            <p>Keep your CareerIQ account secure with a strong password.</p>
          </div>
        </div>

        {passwordMessage && (
          <div className="profile-alert profile-alert-success">
            <CheckCircle2 size={17} />
            {passwordMessage}
          </div>
        )}

        {passwordError && (
          <div className="profile-alert profile-alert-error">
            <AlertCircle size={17} />
            {passwordError}
          </div>
        )}

        <form onSubmit={handlePasswordChange}>
          <div className="password-fields">
            <div className="profile-field">
              <label htmlFor="currentPassword">Current Password</label>

              <div className="password-input-wrap">
                <input
                  id="currentPassword"
                  type={showCurrentPassword ? "text" : "password"}
                  value={currentPassword}
                  onChange={(event) => setCurrentPassword(event.target.value)}
                  placeholder="Enter current password"
                  autoComplete="current-password"
                />

                <button
                  type="button"
                  aria-label={showCurrentPassword ? "Hide password" : "Show password"}
                  onClick={() => setShowCurrentPassword((value) => !value)}
                >
                  {showCurrentPassword ? <EyeOff size={17} /> : <Eye size={17} />}
                </button>
              </div>
            </div>

            <div className="profile-field">
              <label htmlFor="newPassword">New Password</label>

              <div className="password-input-wrap">
                <input
                  id="newPassword"
                  type={showNewPassword ? "text" : "password"}
                  value={newPassword}
                  onChange={(event) => setNewPassword(event.target.value)}
                  placeholder="Enter new password"
                  autoComplete="new-password"
                />

                <button
                  type="button"
                  aria-label={showNewPassword ? "Hide password" : "Show password"}
                  onClick={() => setShowNewPassword((value) => !value)}
                >
                  {showNewPassword ? <EyeOff size={17} /> : <Eye size={17} />}
                </button>
              </div>
            </div>

            <div className="profile-field">
              <label htmlFor="confirmPassword">Confirm New Password</label>

              <div className="password-input-wrap">
                <input
                  id="confirmPassword"
                  type={showConfirmPassword ? "text" : "password"}
                  value={confirmPassword}
                  onChange={(event) => setConfirmPassword(event.target.value)}
                  placeholder="Confirm new password"
                  autoComplete="new-password"
                />

                <button
                  type="button"
                  aria-label={showConfirmPassword ? "Hide password" : "Show password"}
                  onClick={() => setShowConfirmPassword((value) => !value)}
                >
                  {showConfirmPassword ? <EyeOff size={17} /> : <Eye size={17} />}
                </button>
              </div>
            </div>
          </div>

          <div className="password-note">
            <ShieldCheck size={16} />
            Your new password must contain at least 8 characters.
          </div>

          <div className="profile-form-actions">
            <button
              type="submit"
              className="profile-primary-btn"
              disabled={savingPassword}
            >
              <LockKeyhole size={15} />
              {savingPassword ? "Updating..." : "Update Password"}
            </button>
          </div>
        </form>
      </section>
    </div>
  );
}

export default ProfileSettings;
