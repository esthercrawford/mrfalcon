set -e
sh run assembly.py
sh run validate.py &
p=$!
sh run viewer.py
wait "$p"
