#!/bin/bash
# Pure-LSH replication driver: 4 surrogate workers (nice), merge, then the replication script. Logs in logs/lshpure_*.log
HERE="$(cd "$(dirname "$0")" && pwd)"; cd ~/lsh-work/study13_metric_extensions || exit 1
PY=~/lsh-work/.venv/bin/python
for i in 0 1 2 3; do nice -n 12 $PY "$HERE"/lshpure_surrogates.py $i 4 > logs/lshpure_surr_w$i.log 2>&1 & done
wait
$PY "$HERE"/lshpure_surrogates.py --merge > logs/lshpure_surr_merge.log 2>&1
nice -n 5 $PY "$HERE"/lshpure_replication.py > logs/lshpure_replication.log 2>&1
echo "DRIVER_DONE rc=$?" >> logs/lshpure_replication.log
