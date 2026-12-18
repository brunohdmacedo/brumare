#!/bin/bash
# mgh2_Fe: MgH2 com Fe, cálculo do autor (B. H. D. Macedo, TCC (Engenharia Física, UNILA, 2025), https://dspace.unila.edu.br/handle/123456789/9251)
# Exemplo de job SLURM para rodar o BrUMaRe depois de um cálculo CASTEP.
# Envie com:  sbatch slurm_brumare.sh mgh2_Fe
#SBATCH --job-name=brumare
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:30:00
#SBATCH --output=bruma_%j.log

SEED="${1:-mgh2_Fe}"
cd "$SLURM_SUBMIT_DIR"
# module load python/3.11        # descomente/ajuste conforme o cluster
export MPLBACKEND=Agg            # sem display
python3 brumare.py "$SEED" -e Mg,H,Fe --planes todos --vesta --quiet
# com o BrUMaRe instalado via pip:   brumare "$SEED" -e Mg,H,Fe --planes todos --vesta
