#!/usr/bin/env python3
import sys,json
s=' '.join(sys.argv[1:]) or 'semiconductor fab'
print(json.dumps({'subject':s,'forms':['normal','2.0','phone'],'databases':4,'replacement':'simulator, honestly labeled'},indent=2))
