# bash stick/plates.sh street:cling kitchen:bite ...   -> public/stick/plates/<view>.{jpg,json,bin} (Cycles background, camera, depth)
mkdir -p public/stick/plates
# DEPTH=1: only redo camera and depth, keep the picture
# street:down_b = the same view without our building (loaded behind the front picture)
for x in "$@"; do a=$SECONDS; v=${x#*:}; B=; [[ $v == *_b ]] && B=--back; /root/bl/bin/python tools/bl/${x%%:*}.py --view ${v%_b} $B --plate ${DEPTH:+--depth} --out public/stick/plates/${x#*:} --w ${W:-2240} --spp ${SPP:-16} 2>&1 | grep -E "Error|error|TABLE" | grep -v CUEW; r=${PIPESTATUS[0]}; [ "$r" = 0 ] || echo "FAILED $x exit $r (137 = out of memory: use a smaller W)"; rm -f public/stick/plates/${x#*:}.png; echo "PLATE $x $((SECONDS-a))s"; done
