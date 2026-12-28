#!/bin/sh
# every heavy job goes through here, one at a time: 6 GB in total, 8 threads worth of cpu, lowest priority
exec flock /tmp/film_job.lock systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 -p CPUQuota=800% env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 19 "$@"
