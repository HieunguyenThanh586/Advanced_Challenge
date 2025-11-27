#!/bin/bash
#SBATCH --job-name=rogue-student
#SBATCH --partition=general
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=2G
#SBATCH --time=00:10:00
#SBATCH --output=logs/rogue_student_%j.out
#SBATCH --error=logs/rogue_student_%j.err

set -euo pipefail

WORKDIR="${SLURM_SUBMIT_DIR:-$PWD}"
cd "$WORKDIR"
mkdir -p logs

module purge
module load python/3.10 || true


pip install --user --quiet pandas numpy

# Run generator and renderer
echo "Running challenge generator..."
python challenge_generator.py

echo "Running renderer..."
python renderer.py

echo "Challenge generation complete!"
echo "Output files: challenge.json, challenge.html, challenge.md"
