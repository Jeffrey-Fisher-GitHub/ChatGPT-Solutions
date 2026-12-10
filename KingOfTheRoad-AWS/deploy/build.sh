#!/usr/bin/env bash
set -euo pipefail
# Run from game repo root on a workstation or CI with JDK 21 and several GB of RAM.
bash ./gradlew :backend:bootJar :html:dist --no-daemon --max-workers=1
mkdir -p deployment-output
find backend/build/libs -maxdepth 1 -name '*.jar' ! -name '*-plain.jar' -print
test -f html/build/dist/index.html
# Backend JAR name depends on Gradle version/project settings.
jars=(backend/build/libs/*.jar)
selected=()
for jar in "${jars[@]}"; do [[ "$jar" == *-plain.jar ]] || selected+=("$jar"); done
[[ ${#selected[@]} -eq 1 ]] || { echo "Expected exactly one executable JAR"; exit 1; }
cp "${selected[0]}" deployment-output/kotr-backend.jar
tar -C html/build/dist -czf deployment-output/kotr-web.tar.gz .
