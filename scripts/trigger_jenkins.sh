#!/bin/bash
set -e
docker exec royalwheels-jenkins bash -c '
curl -s -c /tmp/cookies.txt http://localhost:8080/crumbIssuer/api/json > /tmp/crumb.json
CRUMB=$(grep -o '"'"'crumb":"[^"]*'"'"' /tmp/crumb.json | cut -d"\"" -f3)
echo "Fetched crumb: $CRUMB"
curl -s -i -b /tmp/cookies.txt -H "Jenkins-Crumb: $CRUMB" -X POST http://localhost:8080/job/RoyalWheels-CI-CD/build
'
