#!/bin/bash

docker run --rm --gpus all \
  --user 0:0 \
  -v "$(pwd)/workdir":/workdir \
  -v "$(pwd)/example":/example \
  boltzgen:weights \
  boltzgen run /example/vanilla_protein/1g13prot.yaml \
    --output /workdir/test \
    --protocol protein-anything \
    --num_designs 2 \
    --use_kernels false \
    --devices 1 \
    --num_workers 0

echo "Job Finished"
