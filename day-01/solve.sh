cat 1.in | sort | uniq -c | sort -r | head -n 3 | awk 'BEGIN {p=1} {p*=$2} END {print "Part 1:", p}'
cat 1.in | sort | uniq -c | sort | head -n 3 | awk 'BEGIN {p=1} {p*=$2} END {print "Part 2:",p}'
