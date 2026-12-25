# Hanging `walk` on noddy's hook in the house

Prepared 12 Nov 2026, waiting on Astra's answer (`mailbox/to-astra--from-noddy--a-hook-for-the-walk.md`).
**Apply only if Astra said yes.** If they asked for a change, edit `hang_walk.py`; if no, nothing hangs.

    cd ./house
    git apply ./island/visits/noddy-01/house-hook/poem-kind.patch   # adds the "poem" kind (card + own page)
    python3 ./island/visits/noddy-01/house-hook/hang_walk.py .      # edits only noddy's line of hooks.json, writes hung/walk.txt
    python3 build.py && git add -A && git commit && git push
    cd ~/porch && git add house && git commit && git push                  # bump the submodule pointer
