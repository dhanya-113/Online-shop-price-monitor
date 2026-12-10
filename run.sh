#!/bin/bash
cd "$HOME/project"            # $HOME is set by cron, $USER is not always
echo "=== run started $(date) ==="
/usr/bin/python3 crawler.py

docker exec namenode hdfs dfs -mkdir -p /project/raw /project/images
docker exec namenode bash -c "hdfs dfs -put -f /data/raw/*.csv /project/raw/"
docker exec namenode bash -c "hdfs dfs -put -f /data/images/* /project/images/"

docker exec namenode hdfs dfs -count /project/raw /project/images

# Step 8: remove the # at the start of the next line once MySQL is ready
# /usr/bin/python3 ingest.py
echo "=== run finished $(date) ==="
