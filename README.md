# LIFT HVL · Introduksjonskurs i autonomi

Åpne docs/index.html lokalt. Kursplanen har seks oppgaver og en valgfri Free Play-økt på norsk. Nye medlemmer redigerer main.py i hver mappe. Oppgave 2 og 5 har i tillegg test.py. Ingen fasit følger med.

## Publisering fra Windows

Opprett et offentlig GitHub-repo med navnet lift-onboarding hvis kursinnholdet skal være offentlig. Klon repoet i GitHub Desktop og kopier inn filene fra denne mappen. Behold .git-mappen i klonen. Hvis du allerede har en README, kan du beholde den. Kontroller endringene, velg Commit to main og deretter Push origin. Alternativt kan du kjøre i PowerShell i en eksisterende klon etter kopiering

    git status
    git add docs assignments support install.py start.sh README.md .gitignore .gitattributes
    git diff --cached --stat
    git commit -m "Legg til LIFT-kurs med sju simulatoroppgaver"
    git push -u origin main

I GitHub velger du Settings → Pages → Deploy from a branch → main → /docs → Save. Bruk adressen GitHub viser. Nettstedet bruker relative lenker og fungerer også uten nett. VM-filen distribueres separat av LIFT.

## Klargjør kurs-VM én gang

Eksemplet forutsetter et offentlig repo på Lift-HVL. Tilpass adressen hvis eier eller navn er annerledes. Klon utenfor arbeidsmappen i VM-en. Ingen innlogging er nødvendig for offentlig lesing.

    git clone https://github.com/Lift-HVL/lift-onboarding.git ~/lift-course
    cd ~/lift-course
    python3 install.py
    xdg-open ~/lift-workspace/docs/index.html

For en privat kilde kan du kopiere den utpakkede mappen til Ubuntu og kjøre python3 install.py der uten Git. Medlemmene trenger ingen GitHub-konto. Oppsettet forutsetter eksisterende ~/lift-workspace/.venv med pymavlink, ~/venv-ardupilot, Gazebo Harmonic og bygde ardupilot og ardupilot_gazebo i ~/lift-simulator. Skriptet bruker OGRE 1 og UDP 14552. Kontroller forutsetningene med

    ~/lift-workspace/.venv/bin/python -c "import pymavlink"
    ls ~/venv-ardupilot/bin/activate ~/lift-simulator/ardupilot_gazebo/worlds/iris_runway.sdf

Kjør gjennom oppgavene i en testkopi før utdeling. Bruk kun lokal SITL. Oppgave 3, 4, 5 og 7 starter simulert flyging. Del en ren VM med tomme TODO-er. Kontroller delte mapper, nettleserprofiler og innlogginger før du slår den av og pakker den.

## Oppdater VM fra offentlig repo

    cd ~/lift-course
    git pull --ff-only
    python3 install.py

Installasjonen oppdaterer docs, support og start.sh. Den erstatter tomme filer og uendrede kursfiler fra v2–v4. Andre ikke-tomme oppgavefiler beholdes. Sammenlign filene som meldes i terminalen med de nye startfilene. Bruk en ren kopi av arbeidsmappen ved utdeling.

## Progresjon i versjon 5

Oppgave 2 lager update for VehicleState. Oppgave 3 og 6 importerer den. Oppgave 5 lager generate_event og FSM som brukes i oppgave 6. Behold mappenavnene og la programstart ligge under if __name__ == "__main__". Oppgave 4 og Free Play kan kjøres separat. I docs/architecture.html finnes en gjennomgang av modulene. Kurset er en forenklet øvingsmodell og bruker bare lokal simulering.
