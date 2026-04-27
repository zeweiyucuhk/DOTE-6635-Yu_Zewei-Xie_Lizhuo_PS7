#!/usr/bin/env bash
set -euo pipefail

mkdir -p data/raw/released_results original/code original/paper

curl -L https://huggingface.co/datasets/CardinalOperations/IndustryOR/resolve/main/IndustryOR.json \
  -o data/raw/IndustryOR.json

curl -L https://huggingface.co/datasets/CardinalOperations/OR-Instruct-Data-3K/resolve/main/OR-Instruct-Data-3K.json \
  -o data/raw/OR-Instruct-Data-3K.json

if [ ! -d original/code/ORLM ]; then
  git clone --depth 1 https://github.com/Cardinal-Operations/ORLM.git original/code/ORLM
fi

cp original/code/ORLM/results/NL4OPT.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl \
  data/raw/released_results/NL4OPT.executed.jsonl
cp original/code/ORLM/results/MAMO.EasyLP.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl \
  data/raw/released_results/MAMO_EasyLP.executed.jsonl
cp original/code/ORLM/results/MAMO.ComplexLP.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl \
  data/raw/released_results/MAMO_ComplexLP.executed.jsonl
cp original/code/ORLM/results/IndustryOR.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl \
  data/raw/released_results/IndustryOR.executed.jsonl
