#!/bin/bash
#SBATCH --job-name=robinia_struct_clam
#SBATCH -p general
#SBATCH -N 1
#SBATCH -n 20
#SBATCH --mem=64G
#SBATCH -t 48:00:00
#SBATCH -o struct_%j.out
#SBATCH -e struct_%j.err
#SBATCH --mail-type=BEGIN,FAIL,END


CLUSTER_ID="struct_${SLURM_JOB_ID}"

ipcluster start -n 20 --cluster-id="${CLUSTER_ID}" --daemonize
sleep 20

python -u run_structure.py "${CLUSTER_ID}"

ipcluster stop --cluster-id="${CLUSTER_ID}"