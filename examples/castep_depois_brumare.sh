#!/bin/bash
# mgh2_Fe: MgH2 com Fe, cálculo do autor (B. H. D. Macedo, TCC (Engenharia Física, UNILA, 2025), https://dspace.unila.edu.br/handle/123456789/9251)
# Exemplo: rodar o CASTEP e, na sequência, o BrUMaRe no mesmo job SLURM.
#SBATCH --job-name=castep+brumare
#SBATCH --ntasks=32
#SBATCH --time=24:00:00
SEED=mgh2_Fe
cd "$SLURM_SUBMIT_DIR"
srun castep.mpi "$SEED"                         # ajuste ao executável do seu cluster
export MPLBACKEND=Agg
python3 brumare.py "$SEED" -e Mg,H,Fe --quiet     # figuras e .dat em ${SEED}_plots/
