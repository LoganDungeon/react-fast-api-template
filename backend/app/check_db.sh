#!/bin/sh

# checks if the database file exists, if not, copies the initial database file
# DB_FILE and INIT_DB_FILE have to be set in the dockerfile

# Check if the DB file exists
if [ ! -f "$DB_FILE_PATH" ]; then
    echo "Database file not found, copying the initial DB file..."
    mkdir -p "$DB_FOLDER_PATH"
    cp "$DB_INIT_FILE" "$DB_FILE_PATH"
else
    echo "Database file exists, no need to copy."
fi
