#!/bin/bash
# mgh2_Fe: MgH2 com Fe, cálculo do autor (B. H. D. Macedo, TCC (Engenharia Física, UNILA, 2025), https://dspace.unila.edu.br/handle/123456789/9251)
# Exemplo de job PBS/Torque. Envie com:  qsub -v SEED=mgh2_Fe pbs_brumare.sh
#PBS -N brumare
#PBS -l nodes=1:ppn=1,walltime=00:30:00,mem=4gb
#PBS -j oe
cd "$PBS_O_WORKDIR"
export MPLBACKEND=Agg
python3 brumare.py "${SEED:-mgh2_Fe}" -e Mg,H,Fe --planes todos --vesta --quiet
