#!/bin/bash
# run.sh RUN — состояние рендера
curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs/$1/jobs?per_page=100" | python3 -c "
import json,sys
J=json.load(sys.stdin)['jobs'];c={}
for j in J:
    k=j['conclusion'] or j['status'];c[k]=c.get(k,0)+1
print(c,[j['name'] for j in J if j['conclusion'] in('failure','cancelled')])"
