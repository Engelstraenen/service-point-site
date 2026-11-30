#!/bin/zsh
# Aufruf: tools/hol5s.sh "name=uuid name=uuid ..."  → assets-roh/v5/<name>.png (erste Fundstelle gewinnt)
cd "${0:A:h}/../assets-roh/v5"
for kv in ${=1}; do n=${kv%%=*}; u=${kv#*=}; [[ -s $n.png ]] && continue; curl -s -o $n.png "https://edit.comfyonline.app/result/$u.png" && echo "geladen $n $(( $(stat -f%z $n.png)/1024 )) KB"; done
