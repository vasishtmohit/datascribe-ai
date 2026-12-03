from core import retrieve,run
assert retrieve("annual leave")[0]["source"]=="leave"
assert run("xyzzy")["sources"]==[]
