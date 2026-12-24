# Where these units come from

Every file here but `image.golden`, this page, the `ontology` link and `build/` is a copy of nina-narratives
`workspaces/car/domains` (links followed), kept as copies because the plugin is installed alone. Never changed
here: a difference is a re-sync, and certify.sh fails on one.

| Units | From |
|---|---|
| composition.yaml, director/ | nina-narratives workspaces/car/domains: the car's own |
| everything else (her twelve members, their interfaces, capacity) | nina-narratives workspaces/personality/domains and what it draws on, through the car workspace's links |
| ontology: **a link, never a copy** | nina-narratives ontology/ beside this checkout |

Her twelve members are the same as at home, file for file. What differs is the director: it takes her ontology
without five of its rules and adds three units for the car (ontology/policy/authority, ontology/policy/driving,
ontology/policy/judging).

The image built here (v-5bdea8d8f1df) and the one nina-narratives builds from the same files (workspaces/car,
v-8f554273a5a4) are the same rules: every member's compiled program is the same, and the director's include keys
are equal. Their hashes differ in the five core members' source keys only, which take in where a file was read
from (links there, copies here).
