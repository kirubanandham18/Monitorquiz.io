"""
Academic Email Service - FREE using Brevo (Sendinblue) SMTP
9,000 emails/month completely free - perfect for academic institutions
"""

import os
import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
from flask import url_for
from datetime import datetime

class BrevoEmailService:
    """
    Completely free email service using Brevo (Sendinblue) SMTP
    - 9,000 emails/month forever free
    - Perfect for academic institutions
    - Professional email templates
    """
    
    def __init__(self):
        self.smtp_server = 'smtp-relay.brevo.com'
        self.smtp_port = 587
        self.username = os.environ.get('BREVO_SMTP_USERNAME', '')
        self.password = os.environ.get('BREVO_SMTP_PASSWORD', '')
        self.sender_email = os.environ.get('BREVO_SENDER_EMAIL', 'noreply@bigbossizzz.com')
        self.sender_name = os.environ.get('BREVO_SENDER_NAME', 'BigBossizzz Academic Platform')
        
        # Validate critical configuration with development flexibility
        self.is_development = (
            os.environ.get('FLASK_ENV', '').lower() in ['development', 'dev'] or 
            os.environ.get('DEBUG', '').lower() in ['true', '1', 'on'] or
            os.environ.get('REPLIT', '') == '1' or  # Replit environment
            not os.environ.get('FLY_APP_NAME', '')  # Not on Fly.io = development
        )
        
        if not self.username or not self.password:
            if not self.is_development:
                raise ValueError("❌ CRITICAL: BREVO_SMTP_USERNAME and BREVO_SMTP_PASSWORD not set. Email system cannot function!")
            else:
                logging.warning("⚠️ DEVELOPMENT: Brevo credentials not set. Email service will use mock mode.")
    
    def send_email(self, 
                   to_email: str, 
                   subject: str, 
                   html_content: Optional[str] = None,
                   text_content: Optional[str] = None,
                   from_email: Optional[str] = None,
                   from_name: str = "BigBossizzz Academic Platform") -> bool:
        """Send email using Brevo's free SMTP"""
        
        if not self.username or not self.password:
            if self.is_development:
                logging.info(f"📧 DEVELOPMENT: Mock email sent to {to_email} with subject: {subject}")
                return True
            else:
                logging.error("Cannot send email: Brevo credentials not configured")
                return False
        
        # Use configured sender or default
        if not from_email:
            from_email = self.sender_email
        
        # Use configured sender name
        if not from_name or from_name == "BigBossizzz Academic Platform":
            from_name = self.sender_name
        
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = f"{from_name} <{from_email}>"
            msg['To'] = to_email
            
            # Add content (prefer HTML over text)
            if text_content:
                text_part = MIMEText(text_content, 'plain')
                msg.attach(text_part)
            
            if html_content:
                html_part = MIMEText(html_content, 'html')
                msg.attach(html_part)
            
            if not html_content and not text_content:
                logging.error("No email content provided")
                return False
            
            # Connect to SMTP server and send
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.username, self.password)
                server.send_message(msg)
            
            logging.info(f"✅ Email sent successfully to {to_email}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Email service error: {e}")
            return False

# Global email service instance
brevo_service = BrevoEmailService()

def send_verification_email(user):
    """Send email verification to user - Compatible with existing registration flow"""
    try:
        # Use existing verification token (already generated and committed in register)
        token = user.verification_token
        if not token:
            logging.error("❌ No verification token found for user")
            return False
        verification_url = url_for('verify_email', token=token, _external=True)
        
        subject = '🎓 Verify Your BigBossizzz Academic Account'
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                .container {{ max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; }}
                .eye-logo {{ font-size: 48px; margin-bottom: 10px; }}
                .content {{ padding: 30px; background-color: #f8f9fa; }}
                .button {{ display: inline-block; padding: 15px 30px; background: #28a745; color: white; text-decoration: none; border-radius: 8px; font-weight: bold; }}
                .verification-box {{ background: white; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #28a745; }}
                .footer {{ text-align: center; padding: 20px; color: #6c757d; font-size: 12px; }}
                .url-box {{ background: #e9ecef; padding: 10px; border-radius: 4px; font-family: monospace; word-break: break-all; margin: 10px 0; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="eye-logo">👁️</div>
                    <h1>BigBossizzz</h1>
                    <p>Academic Examination Platform</p>
                </div>
                <div class="content">
                    <h2>Welcome {user.username}!</h2>
                    <p>Thank you for joining BigBossizzz as a <strong>{user.role.title()}</strong>.</p>
                    
                    <div class="verification-box">
                        <h3>📧 Verify Your Academic Email</h3>
                        <p>To complete your registration and access academic features, please verify your email address.</p>
                        
                        <div style="text-align: center; margin: 25px 0;">
                            <a href="{verification_url}" class="button">✅ Verify Email Address</a>
                        </div>
                    </div>
                    
                    <p><strong>Can't click the button?</strong> Copy and paste this link:</p>
                    <div class="url-box">{verification_url}</div>
                    
                    <p>⏰ <strong>Important:</strong> This verification link expires in 24 hours for security.</p>
                    
                    <h3>📚 What's Next After Verification:</h3>
                    <ul>
                        <li>Access to academic dashboard</li>
                        <li>Join or create quiz sessions</li>
                        <li>Proctored examination system</li>
                        <li>Real-time academic monitoring</li>
                    </ul>
                </div>
                <div class="footer">
                    <p>© 2025 BigBossizzz Academic Platform</p>
                    <p>This is an automated academic verification email.</p>
                    <p>If you didn't create this account, please ignore this email.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Send using Brevo
        return brevo_service.send_email(
            to_email=user.email,
            subject=subject,
            html_content=html_content,
            from_name="BigBossizzz Academic Team"
        )
        
    except Exception as e:
        logging.error(f"❌ Failed to send verification email to {user.email}: {str(e)}")
        return False

def send_credentials_email(user, temp_password):
    """Send login credentials to verified user"""
    try:
        subject = '🔑 Your BigBossizzz Academic Login Credentials'
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                .container {{ max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; }}
                .content {{ padding: 30px; background-color: #f8f9fa; }}
                .credentials {{ background: white; padding: 20px; border-radius: 8px; margin: 20px 0; border: 2px solid #28a745; }}
                .button {{ display: inline-block; padding: 12px 30px; background: #007bff; color: white; text-decoration: none; border-radius: 5px; }}
                .warning {{ background: #fff3cd; border: 1px solid #ffeaa7; padding: 15px; border-radius: 5px; margin: 15px 0; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>👁️ BigBossizzz</h1>
                    <p>Your Academic Account is Ready!</p>
                </div>
                <div class="content">
                    <h2>🎓 Hello {user.username}!</h2>
                    <p>Your academic account has been verified successfully. You can now access the BigBossizzz examination platform.</p>
                    
                    <div class="credentials">
                        <h3>🔐 Your Login Credentials:</h3>
                        <table style="width: 100%; font-family: monospace;">
                            <tr><td><strong>Username:</strong></td><td>{user.username}</td></tr>
                            <tr><td><strong>Email:</strong></td><td>{user.email}</td></tr>
                            <tr><td><strong>Password:</strong></td><td>{temp_password}</td></tr>
                            <tr><td><strong>Role:</strong></td><td>{user.role.title()}</td></tr>
                        </table>
                    </div>
                    
                    <div class="warning">
                        ⚠️ <strong>Security Notice:</strong> Please change your password after first login for account security.
                    </div>
                    
                    <p style="text-align: center;">
                        <a href="{url_for('login', _external=True)}" class="button">🚀 Login to Platform</a>
                    </p>
                    
                    <h3>📚 Academic Features Available:</h3>
                    <ul>
                        <li>Secure proctored examinations</li>
                        <li>Real-time violation monitoring</li>
                        <li>Academic progress tracking</li>
                        <li>Course and quiz management</li>
                    </ul>
                </div>
            </div>
        </body>
        </html>
        """
        
        return brevo_service.send_email(
            to_email=user.email,
            subject=subject,
            html_content=html_content,
            from_name="BigBossizzz Academic Team"
        )
        
    except Exception as e:
        logging.error(f"❌ Failed to send credentials email: {str(e)}")
        return False

def send_login_notification(user, login_event=None):
    """Send login notification (compatible with routes.py)"""
    try:
        subject = f'🔔 Academic Login Alert - {user.username}'
        
        login_time = login_event.login_time if login_event else datetime.now()
        
        html_content = f"""
        <div style="font-family: Arial, sans-serif; max-width: 500px;">
            <h3>👁️ BigBossizzz Academic Login Alert</h3>
            <p><strong>Account:</strong> {user.username} ({user.email})</p>
            <p><strong>Role:</strong> {user.role.title()}</p>
            <p><strong>Login Time:</strong> {login_time.strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Academic Platform:</strong> BigBossizzz</p>
            <p>If this wasn't you, please contact academic support immediately.</p>
        </div>
        """
        
        return brevo_service.send_email(
            to_email=user.email,
            subject=subject,
            html_content=html_content,
            from_name="BigBossizzz Academic Security"
        )
        
    except Exception as e:
        logging.error(f"❌ Login notification failed: {str(e)}")
        return False

def send_host_login_notification(host, user=None, login_event=None):
    """Send special login notification for hosts/admins (compatible with routes.py)"""
    # Handle the specific signature expected by routes.py
    actual_user = user if user else host
    return send_login_notification(actual_user, login_event)

def send_violation_alert(instructor_email: str, student_name: str,
                       quiz_title: str, violation_details: str) -> bool:
    """Send real-time violation alert to instructor"""
    try:
        subject = f"🚨 URGENT: Academic Violation Alert - {student_name}"
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                .container {{ max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif; }}
                .alert {{ background: #dc3545; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; }}
                .violation-box {{ background: #fff3cd; border: 2px solid #ffc107; padding: 20px; border-radius: 8px; margin: 20px 0; }}
                .button {{ display: inline-block; padding: 12px 24px; background: #dc3545; color: white; text-decoration: none; border-radius: 5px; }}
                .urgent {{ font-size: 18px; font-weight: bold; color: #dc3545; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="alert">
                    <h1>🚨 URGENT ACADEMIC VIOLATION</h1>
                    <p>Immediate attention required</p>
                </div>
                <div class="content">
                    <p class="urgent">Academic integrity violation detected during examination!</p>
                    
                    <div class="violation-box">
                        <h3>📋 Violation Details:</h3>
                        <p><strong>Student:</strong> {student_name}</p>
                        <p><strong>Examination:</strong> {quiz_title}</p>
                        <p><strong>Violation:</strong> {violation_details}</p>
                        <p><strong>Time:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}</p>
                    </div>
                    
                    <p><strong>Action Required:</strong> Please review the live monitoring dashboard immediately to assess the situation.</p>
                    
                    <p style="text-align: center;">
                        <a href="{url_for('admin_dashboard', _external=True)}" class="button">🔍 View Admin Dashboard</a>
                    </p>
                    
                    <hr>
                    <p style="color: #666; font-size: 12px;">
                        This is an automated academic integrity alert from BigBossizzz platform.
                        Immediate instructor review recommended.
                    </p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return brevo_service.send_email(
            to_email=instructor_email,
            subject=subject,
            html_content=html_content,
            from_name="BigBossizzz Academic Security"
        )
        
    except Exception as e:
        logging.error(f"❌ Failed to send violation alert: {str(e)}")
        return False

def create_quiz_notifications(quiz, participants):
    """Create in-app notifications for quiz creation (simplified - no emails)"""
    if not participants:
        logging.info("No participants to notify for quiz creation")
        return True
        
    try:
        course_name = quiz.course.name if quiz.course else "General"
        notification_count = 0
        
        for participant in participants:
            # Create in-app notification only
            try:
                from models import Notification
                notification = Notification(
                    user_id=participant.id,
                    quiz_id=quiz.id,
                    course_id=quiz.course_id,
                    title=f'New Quiz: {quiz.title}',
                    message=f'A new quiz "{quiz.title}" has been created in {course_name}. Time limit: {quiz.time_limit} minutes.',
                    notification_type='quiz_created'
                )
                from app import db
                db.session.add(notification)
                notification_count += 1
            except Exception as e:
                logging.error(f"Failed to create notification for user {participant.id}: {e}")
        
        # Commit all notifications
        try:
            db.session.commit()
            logging.info(f"Created {notification_count} in-app notifications for quiz '{quiz.title}'")
            return True
        except Exception as e:
            logging.error(f"Failed to commit notifications: {e}")
            db.session.rollback()
            return False
            
    except Exception as e:
        logging.error(f"Error in create_quiz_notifications: {e}")
        return False

def send_quiz_notification_sync(notification_data, participants):
    """Send quiz creation notification to enrolled participants (synchronous)"""
    if not participants:
        logging.info("No participants to notify for quiz creation")
        return True
        
    try:
        # Extract precomputed data
        quiz_title = notification_data['quiz_title']
        course_name = notification_data['course_name']
        subject = f'📚 New Quiz Available: {quiz_title}'
        
        # Format quiz schedule info from precomputed strings
        schedule_info = ""
        if notification_data['available_from']:
            schedule_info += f"Available from: {notification_data['available_from']}<br>"
        if notification_data['available_until']:
            schedule_info += f"Available until: {notification_data['available_until']}<br>"
        if notification_data['scheduled_for']:
            schedule_info += f"Scheduled for: {notification_data['scheduled_for']}<br>"
        
        notification_count = 0
        email_count = 0
        
        for participant in participants:
            # Create in-app notification
            try:
                from models import Notification
                notification = Notification(
                    user_id=participant.id,
                    quiz_id=notification_data['quiz_id'],
                    course_id=notification_data['course_id'],
                    title=f'New Quiz: {quiz_title}',
                    message=f'A new quiz "{quiz_title}" has been created in {course_name}. Time limit: {notification_data["time_limit"]} minutes.',
                    notification_type='quiz_created'
                )
                from app import db
                db.session.add(notification)
                notification_count += 1
            except Exception as e:
                logging.error(f"Failed to create notification for user {participant.id}: {e}")
            
            # Send email notification with precomputed content
            try:
                html_content = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <style>
                        .container {{ max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif; }}
                        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; text-align: center; }}
                        .content {{ padding: 30px; background-color: #f8f9fa; }}
                        .quiz-info {{ background: white; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #007bff; }}
                        .schedule-box {{ background: #e3f2fd; padding: 15px; border-radius: 8px; margin: 15px 0; }}
                        .button {{ display: inline-block; padding: 15px 30px; background: #007bff; color: white; text-decoration: none; border-radius: 8px; font-weight: bold; }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <div class="header">
                            <h1>📚 Quiz Notification</h1>
                            <p>{course_name}</p>
                        </div>
                        <div class="content">
                            <h2>Hello {participant.username}!</h2>
                            <p>A new quiz has been created and is available for you to take.</p>
                            
                            <div class="quiz-info">
                                <h3>📝 {quiz_title}</h3>
                                <p><strong>Course:</strong> {course_name}</p>
                                <p><strong>Description:</strong> {notification_data['quiz_description'] or 'No description provided'}</p>
                                <p><strong>Time Limit:</strong> {notification_data['time_limit']} minutes</p>
                                <p><strong>Questions:</strong> Shuffled for each attempt</p>
                                
                                {f'<div class="schedule-box"><h4>📅 Schedule Information</h4>{schedule_info}</div>' if schedule_info else ''}
                                
                                <div style="text-align: center; margin: 25px 0;">
                                    <a href="{notification_data['dashboard_url']}" class="button">📚 View Dashboard</a>
                                </div>
                            </div>
                            
                            <p><strong>Tips for Success:</strong></p>
                            <ul>
                                <li>Make sure you have a stable internet connection</li>
                                <li>Find a quiet place without distractions</li>
                                <li>Ensure your camera and microphone are working (if proctoring is enabled)</li>
                                <li>Read all questions carefully before answering</li>
                            </ul>
                        </div>
                    </div>
                </body>
                </html>
                """
                
                if sendpulse_service.send_email(
                    to_email=participant.email,
                    subject=subject,
                    html_content=html_content,
                    from_name="BigBossizzz Academic Team"
                ):
                    email_count += 1
                    
            except Exception as e:
                logging.error(f"Failed to send email to {participant.email}: {e}")
        
        # Commit all notifications
        try:
            db.session.commit()
            logging.info(f"Created {notification_count} notifications and sent {email_count} emails for quiz '{quiz_title}'")
            return True
        except Exception as e:
            logging.error(f"Failed to commit notifications: {e}")
            db.session.rollback()
            return False
            
    except Exception as e:
        logging.error(f"Error in send_quiz_notification_sync: {e}")
        return False

# Backward compatibility aliases
# Legacy alias for existing code compatibility
sendpulse_service = brevo_service

# Test function for email service
def test_email_service():
    """Test email service configuration"""
    if not sendpulse_service.username or not sendpulse_service.password:
        return {
            'status': 'error',
            'message': 'SendPulse SMTP credentials not configured',
            'smtp_configured': False,
            'sender_configured': bool(sendpulse_service.sender_email)
        }
    
    return {
        'status': 'ready',
        'message': 'SendPulse email service configured successfully',
        'smtp_configured': True,
        'sender_configured': bool(sendpulse_service.sender_email),
        'monthly_limit': '12,000 emails free',
        'smtp_server': brevo_service.smtp_server
    }