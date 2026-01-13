#!/bin/bash
#SBATCH --job-name=base_gen
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=40
#SBATCH --gres=gpu:1
#SBATCH --time=24:00:00
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err

set -euo pipefail

echo "Job started on $(hostname)"
echo "Job ID: $SLURM_JOB_ID"

# Threading hygiene
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export MKL_NUM_THREADS=$SLURM_CPUS_PER_TASK

mkdir -p logs

# Activate environment if needed
#source ~/.bashrc
conda activate infinigen

# Optional: prevent Blender from packing textures accidentally
export BLENDER_USER_CONFIG="$PWD/.blender_config"
export BLENDER_USER_DATAFILES="$PWD/.blender_data"
export BLENDER_USER_SCRIPTS="$PWD/.blender_scripts"

# Run Infinigen
python -m infinigen.datagen.manage_jobs \
  --output_folder outputs/dataset \
  --overwrite \
  --num_scenes 200 \
  --cleanup big_files \
  --pipeline_configs local_64GB.gin monocular.gin indoor_background_configs.gin \
  --configs singleroom.gin fast_solve.gin \
  --pipeline_overrides get_cmd.driver_script='infinigen_examples.generate_indoors' \
  manage_datagen_jobs.num_concurrent=4 \
  --overrides compose_indoors.restrict_single_supported_roomtype=True

echo "Job finished successfully"
