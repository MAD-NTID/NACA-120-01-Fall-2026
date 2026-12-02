log_data = """
[2026-12-02 08:15:23] INFO: User 'admin' successfully logged in from IP address '192.168.1.10'.
[2026-12-02 08:16:45] WARNING: Failed login attempt for user 'john_doe' from IP address '192.168.1.105'.
[2026-12-02 08:17:02] ERROR: Authentication failed for user 'unknown_user'. Invalid username or password.
[2026-12-02 08:18:33] INFO: User 'jane_doe' successfully logged out.
[2026-12-02 08:19:10] WARNING: Multiple failed login attempts detected for user 'admin'.
[2026-12-02 08:20:15] ERROR: Account 'john_doe' has been temporarily locked due to repeated failed login attempts.
[2026-12-02 08:21:40] INFO: User 'admin' successfully authenticated using multi-factor authentication.
[2026-12-02 08:22:05] WARNING: User 'jane_doe' failed multi-factor authentication.
[2026-12-02 08:23:18] INFO: Password reset requested for user 'john_doe'.
[2026-12-02 08:24:51] INFO: User 'john_doe' successfully changed their password.
[2026-12-02 08:25:12] INFO: User 'michael_smith' successfully logged in from IP address '192.168.1.112'.
[2026-12-02 08:26:34] WARNING: Login attempt detected from an unfamiliar IP address '203.0.113.45' for user 'admin'.
[2026-12-02 08:27:09] ERROR: Authentication failed for user 'admin'. Incorrect password supplied.
[2026-12-02 08:28:16] INFO: User 'sarah_wilson' successfully logged in from IP address '192.168.1.120'.
[2026-12-02 08:29:42] INFO: Session created for user 'sarah_wilson'. Session ID 'SID-8F21A9'.
[2026-12-02 08:30:05] WARNING: Session timeout approaching for user 'michael_smith'.
[2026-12-02 08:31:17] INFO: User 'michael_smith' successfully renewed their session.
[2026-12-02 08:32:41] ERROR: Session validation failed for user 'unknown_user'. Invalid session token.
[2026-12-02 08:33:28] INFO: User 'admin' accessed the administrative dashboard.
[2026-12-02 08:34:52] WARNING: User 'john_doe' attempted to access a restricted resource.
[2026-12-02 08:35:16] ERROR: Access denied for user 'john_doe'. Insufficient permissions.
[2026-12-02 08:36:09] INFO: Administrator 'admin' updated permissions for user 'jane_doe'.
[2026-12-02 08:37:44] INFO: User 'jane_doe' successfully logged in from IP address '192.168.1.115'.
[2026-12-02 08:38:21] WARNING: Password expiration warning issued for user 'michael_smith'.
[2026-12-02 08:39:03] INFO: User 'michael_smith' successfully changed their password.
[2026-12-02 08:40:18] ERROR: Password change failed for user 'sarah_wilson'. New password does not meet complexity requirements.
[2026-12-02 08:41:37] INFO: User 'sarah_wilson' successfully completed multi-factor authentication.
[2026-12-02 08:42:11] WARNING: Failed MFA verification for user 'admin'. Invalid authentication code.
[2026-12-02 08:43:29] INFO: User 'admin' successfully completed multi-factor authentication.
[2026-12-02 08:44:06] WARNING: Account 'unknown_user' does not exist. Login attempt originated from '203.0.113.78'.
[2026-12-02 08:45:33] INFO: User 'john_doe' account has been unlocked by administrator 'admin'.
[2026-12-02 08:46:19] INFO: User 'john_doe' successfully logged in from IP address '192.168.1.105'.
[2026-12-02 08:47:52] WARNING: Rate limit exceeded for login requests from IP address '203.0.113.45'.
[2026-12-02 08:48:10] ERROR: Login request rejected due to excessive authentication attempts from IP address '203.0.113.45'.
[2026-12-02 08:49:24] INFO: User 'sarah_wilson' logged out. Session terminated.
[2026-12-02 08:50:41] INFO: User 'jane_doe' accessed resource '/api/profile'.
[2026-12-02 08:51:09] WARNING: Unusual login time detected for user 'admin'.
[2026-12-02 08:52:37] ERROR: Invalid authentication token received from IP address '198.51.100.23'.
[2026-12-02 08:53:15] INFO: User 'michael_smith' successfully logged in using single sign-on.
[2026-12-02 08:54:48] INFO: Single sign-on authentication completed for user 'michael_smith'.
[2026-12-02 08:55:22] WARNING: SSO authentication request rejected. Identity provider certificate validation failed.
[2026-12-02 08:56:03] ERROR: Authentication service unavailable. Connection to identity provider timed out.
[2026-12-02 08:57:19] INFO: Authentication service recovered. Identity provider connection restored.
[2026-12-02 08:58:42] INFO: User 'jane_doe' successfully updated their account email address.
[2026-12-02 08:59:11] WARNING: Email verification pending for account 'jane_doe'.
[2026-12-02 09:00:35] INFO: Email address successfully verified for user 'jane_doe'.
[2026-12-02 09:01:17] ERROR: Password reset token expired for user 'john_doe'.
[2026-12-02 09:02:46] INFO: New password reset token generated for user 'john_doe'.
[2026-12-02 09:03:28] INFO: Password reset successfully completed for user 'john_doe'.
[2026-12-02 09:04:52] WARNING: Password reset requested from an unfamiliar IP address '198.51.100.44'.
[2026-12-02 09:05:13] INFO: User 'admin' successfully logged in from IP address '192.168.1.10'.
[2026-12-02 09:06:37] INFO: Administrator 'admin' created a new account for user 'alex_jones'.
[2026-12-02 09:07:08] INFO: User account 'alex_jones' successfully activated.
[2026-12-02 09:08:29] WARNING: User 'alex_jones' attempted to log in before completing account verification.
[2026-12-02 09:09:44] ERROR: Login denied for user 'alex_jones'. Account is not verified.
[2026-12-02 09:10:16] INFO: User 'alex_jones' successfully verified their account.
[2026-12-02 09:11:53] INFO: User 'alex_jones' successfully logged in from IP address '192.168.1.130'.
[2026-12-02 09:12:27] WARNING: Concurrent login detected for user 'admin' from multiple IP addresses.
[2026-12-02 09:13:41] ERROR: Session rejected for user 'admin'. Session token has been revoked.
[2026-12-02 09:14:09] INFO: Administrator 'admin' revoked an active session for user 'john_doe'.
[2026-12-02 09:15:32] INFO: User 'john_doe' successfully established a new session.
[2026-12-02 09:16:48] WARNING: Suspicious authentication activity detected from IP address '203.0.113.91'.
[2026-12-02 09:17:15] ERROR: Authentication request blocked by intrusion prevention system.
[2026-12-02 09:18:39] INFO: Firewall rule updated to block IP address '203.0.113.91'.
[2026-12-02 09:19:02] INFO: User 'sarah_wilson' successfully logged in from IP address '192.168.1.120'.
[2026-12-02 09:20:26] WARNING: User 'sarah_wilson' attempted to access an unauthorized administrative endpoint.
[2026-12-02 09:21:54] ERROR: HTTP 403 Forbidden returned for user 'sarah_wilson' accessing '/api/admin/users'.
[2026-12-02 09:22:31] INFO: Administrator 'admin' successfully accessed '/api/admin/users'.
[2026-12-02 09:23:08] INFO: User 'admin' created a new administrative role 'security_auditor'.
[2026-12-02 09:24:46] WARNING: Privileged role assignment requested for user 'alex_jones'.
[2026-12-02 09:25:19] INFO: Administrator 'admin' granted role 'security_auditor' to user 'alex_jones'.
[2026-12-02 09:26:42] ERROR: Unauthorized privilege escalation attempt detected for user 'john_doe'.
[2026-12-02 09:27:17] WARNING: Account 'john_doe' flagged for suspicious privilege escalation activity.
[2026-12-02 09:28:33] INFO: Security audit initiated by administrator 'admin'.
[2026-12-02 09:29:51] INFO: Security audit completed. No critical vulnerabilities detected.
[2026-12-02 09:30:14] WARNING: Failed login attempt for user 'root' from IP address '198.51.100.78'.
[2026-12-02 09:31:29] ERROR: Authentication failed for privileged account 'root'.
[2026-12-02 09:32:05] WARNING: Repeated login attempts detected against privileged account 'root'.
[2026-12-02 09:33:48] INFO: Account 'root' authentication temporarily disabled by security policy.
[2026-12-02 09:34:12] INFO: User 'michael_smith' successfully logged out.
[2026-12-02 09:35:37] WARNING: Expired session token presented by user 'jane_doe'.
[2026-12-02 09:36:04] ERROR: API request rejected. Authentication token is invalid or expired.
[2026-12-02 09:37:22] INFO: User 'jane_doe' successfully authenticated and received a new access token.
[2026-12-02 09:38:49] WARNING: Unrecognized device detected during login for user 'alex_jones'.
[2026-12-02 09:39:17] INFO: User 'alex_jones' approved login from a new device.
[2026-12-02 09:40:33] ERROR: Device verification failed for user 'john_doe'.
[2026-12-02 09:41:06] INFO: User 'admin' successfully exported the authentication audit report.
[2026-12-02 09:42:28] WARNING: Large number of account records accessed by administrator 'admin'.
[2026-12-02 09:43:54] INFO: User 'admin' successfully completed an administrative operation.
[2026-12-02 09:44:19] ERROR: Database authentication failed for service account 'auth_service'.
[2026-12-02 09:45:31] INFO: Database connection successfully restored for service account 'auth_service'.
[2026-12-02 09:46:07] WARNING: Authentication database response time exceeded expected threshold.
[2026-12-02 09:47:23] INFO: Authentication database performance returned to normal.
[2026-12-02 09:48:45] ERROR: Authentication request failed due to an internal server error. HTTP status '500'.
[2026-12-02 09:49:12] INFO: Authentication API health check completed successfully.
[2026-12-02 09:50:36] WARNING: Unusual number of password reset requests detected from IP address '198.51.100.90'.
[2026-12-02 09:51:58] ERROR: Password reset request rejected due to security policy.
[2026-12-02 09:52:21] INFO: Administrator 'admin' successfully disabled account 'john_doe' pending security investigation.
[2026-12-02 09:53:47] INFO: Account 'john_doe' successfully re-enabled by administrator 'admin'.
"""

import re

# Matches "User" or "user" followed by a quoted username containing letters and an optional underscore-separated name.
pattern =r'(?:User|user)\s+\'([a-zA-Z]+(?:_[a-zA-Z]+)?)\''

users = re.findall(pattern, log_data)

print(users)