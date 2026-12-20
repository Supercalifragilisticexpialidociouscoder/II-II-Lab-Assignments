#!/bin/bash
# OS Lab - Week 2(2) : Shell script to automate a file-management task
# Uses variables, if-else, case, for / while loops and functions.
# Usage: ./file_manager.sh <directory>

DIR=${1:-workspace}                 # directory to manage (default: workspace)
BACKUP_DIR="$HOME/backups"

if [ ! -d "$DIR" ]; then
    echo "Directory '$DIR' not found - creating it."
    mkdir -p "$DIR"
fi

list_files() {
    echo "Files in $DIR:"
    count=0
    total=0
    for f in "$DIR"/*; do
        if [ -f "$f" ]; then
            size=$(stat -c %s "$f")
            printf "  %-22s %6d bytes\n" "$(basename "$f")" "$size"
            count=$((count + 1))
            total=$((total + size))
        fi
    done
    echo "  Total: $count files, $total bytes"
}

organize_files() {
    moved=0
    for f in "$DIR"/*.*; do
        [ -f "$f" ] || continue
        ext="${f##*.}"
        case "$ext" in
            txt|doc|pdf) folder="documents" ;;
            jpg|png|gif) folder="images" ;;
            sh|py|c)     folder="code" ;;
            tmp|log)     continue ;;          # handled by cleanup
            *)           folder="others" ;;
        esac
        mkdir -p "$DIR/$folder"
        mv "$f" "$DIR/$folder/"
        echo "  moved $(basename "$f") -> $folder/"
        moved=$((moved + 1))
    done
    echo "  $moved file(s) organized."
}

backup_dir() {
    mkdir -p "$BACKUP_DIR"
    name="backup_$(date +%Y%m%d_%H%M%S).tar.gz"
    tar -czf "$BACKUP_DIR/$name" -C "$DIR" .
    echo "  Backup created: $BACKUP_DIR/$name ($(du -h "$BACKUP_DIR/$name" | cut -f1))"
}

cleanup_temp() {
    n=0
    while read -r f; do
        rm -f "$f"
        echo "  deleted $(basename "$f")"
        n=$((n + 1))
    done < <(find "$DIR" -maxdepth 1 \( -name "*.tmp" -o -name "*.log" \))
    if [ $n -eq 0 ]; then
        echo "  No temporary files found."
    else
        echo "  $n temporary file(s) removed."
    fi
}

while true; do
    echo
    echo "===== FILE MANAGER ($DIR) ====="
    echo "1. Create a file      2. List files"
    echo "3. Organize by type   4. Backup directory"
    echo "5. Delete temp files  6. Exit"
    read -p "Enter choice: " choice
    case $choice in
        1) read -p "  File name: " fname
           if [ -e "$DIR/$fname" ]; then
               echo "  '$fname' already exists."
           else
               read -p "  Content  : " text
               echo "$text" > "$DIR/$fname"
               echo "  '$fname' created."
           fi ;;
        2) list_files ;;
        3) organize_files ;;
        4) backup_dir ;;
        5) cleanup_temp ;;
        6) echo "Bye!"; break ;;
        *) echo "  Invalid choice, try again." ;;
    esac
done
