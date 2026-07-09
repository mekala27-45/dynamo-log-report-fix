#!/bin/bash
# Runs the verifier and records the reward that Harbor reads. pytest and the
# CTRF plugin are baked into environment/Dockerfile, so nothing is installed
# here. A reward is written up front so a crash still leaves 0 on disk.
mkdir -p /logs/verifier
echo 0 > /logs/verifier/reward.txt

pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
