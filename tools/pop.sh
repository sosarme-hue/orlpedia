#!/bin/sh
f=/home/user/work/epi/tools/cola-lotes.txt; n=$(head -1 $f); sed -i 1d $f; echo $n
