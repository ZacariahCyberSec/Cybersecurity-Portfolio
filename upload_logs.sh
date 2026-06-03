#!/data/data/com.termux/files/usr/bin/bash

# Define full home path
HOME_DIR="/data/data/com.termux/files/home"

# Log timestamp
echo "Starting upload: $(date)" >> $HOME_DIR/cybersec-portfolio/upload_log_activity.txt

# Upload logs to Google Drive
rclone copy $HOME_DIR/cybersec-portfolio/projects/threat_tracker/logs ZacariahDrive:cybersec-logs \
  --log-file=$HOME_DIR/cybersec-portfolio/upload_log_rclone.txt --log-level INFO

echo "Upload finished: $(date)" >> $HOME_DIR/cybersec-portfolio/upload_log_activity.txt
